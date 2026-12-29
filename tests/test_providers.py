"""Real SDKs against a local server that plays both providers. Nothing leaves the computer."""
import importlib.util
import json
import os
import tempfile
import threading
import unittest
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from unittest import mock

from jvt import judge, providers

VERDICT = 'Fine.\n{"verdict": "accept", "reason": "ok"}'
ANTHROPIC = {
    "id": "msg_1", "type": "message", "role": "assistant", "model": "claude-haiku-5-5", "stop_reason": "end_turn",
    "stop_sequence": None, "content": [{"type": "thinking", "thinking": "", "signature": "x"}, {"type": "text", "text": VERDICT}],
    "usage": {"input_tokens": 1000, "output_tokens": 2000},
}
OPENAI = {
    "id": "resp_1", "object": "response", "created_at": 1, "status": "completed", "model": "gpt-6-luna", "error": None,
    "incomplete_details": None, "instructions": None, "metadata": {}, "parallel_tool_calls": True, "temperature": 1.0,
    "tool_choice": "auto", "tools": [], "top_p": 1.0,
    "output": [
        {"type": "reasoning", "id": "rs_1", "summary": []},
        {"type": "message", "id": "msg_1", "role": "assistant", "status": "completed",
         "content": [{"type": "output_text", "text": VERDICT, "annotations": []}]},
    ],
    "usage": {"input_tokens": 1000, "input_tokens_details": {"cached_tokens": 0}, "output_tokens": 2000,
              "output_tokens_details": {"reasoning_tokens": 1900}, "total_tokens": 3000},
}

GOOGLE = {
    "id": "v1_1", "object": "interaction", "status": "completed", "model": "gemini-3.8-flash",
    "steps": [
        {"type": "thought", "signature": "x"},
        {"type": "model_output", "content": [{"type": "text", "text": VERDICT}]},
    ],
    "usage": {"total_input_tokens": 1000, "total_output_tokens": 100, "total_thought_tokens": 1900, "total_tokens": 3000},
}


class Handler(BaseHTTPRequestHandler):
    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        self.server.requests.append((self.path, body))
        self.server.google_key = self.headers["x-goog-api-key"]
        answers = {"messages": ANTHROPIC, "responses": OPENAI, "interactions": GOOGLE}
        answer = json.dumps(answers[self.path.split("?")[0].rsplit("/", 1)[-1]]).encode()
        if self.server.refuse:
            answer = b'{"error": {"message": "limit: 500 requests per day", "code": "too_many_requests"}}'
            self.send_response(429)
            self.send_header("Retry-After", "3350")
        else:
            self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(answer)))
        self.end_headers()
        self.wfile.write(answer)

    def log_message(self, *arguments):
        pass


def installed(module):
    try:
        return importlib.util.find_spec(module) is not None
    except ModuleNotFoundError:  # The parent package is missing.
        return False


@unittest.skipUnless(all(map(installed, ("anthropic", "openai", "google.genai"))), "SDKs not installed")
class Providers(unittest.TestCase):
    def setUp(self):
        self.server = HTTPServer(("127.0.0.1", 0), Handler)
        self.server.requests, self.server.refuse = [], False
        threading.Thread(target=self.server.serve_forever, daemon=True).start()
        self.addCleanup(self.server.server_close)
        self.addCleanup(self.server.shutdown)
        url = f"http://127.0.0.1:{self.server.server_port}"
        variables = {"ANTHROPIC_BASE_URL": url, "OPENAI_BASE_URL": f"{url}/v1",
                     "ANTHROPIC_API_KEY": "test-value", "OPENAI_API_KEY": "test-value",
                     "GOOGLE_GEMINI_BASE_URL": url, "GEMINI_API_KEY": "test-value", "GOOGLE_API_KEY": "other"}
        patch = mock.patch.dict(os.environ, variables)
        patch.start()
        self.addCleanup(patch.stop)

    def ask(self, name, cost):
        real = providers.load_judge(name)
        reply = real.ask("THE PROMPT", call="free-slots/a secret")
        self.assertEqual(judge.parse_verdict(reply.text), "accept")
        self.assertAlmostEqual(real.cost({"time": "2026-12-31T23:59:59+00:00", "usage": reply.usage}), cost)
        self.assertNotIn("signature", json.dumps(reply.raw))
        (path, body), = self.server.requests
        self.assertNotIn("secret", json.dumps(body))
        return path, body

    def test_anthropic(self):
        path, body = self.ask("claude-haiku-5.5", cost=0.0011)
        self.assertEqual(path, "/v1/messages")
        self.assertEqual(body, {
            "model": "claude-haiku-5-5", "max_tokens": 16000, "output_config": {"effort": "medium"},
            "messages": [{"role": "user", "content": "THE PROMPT"}],
        })

    def test_openai(self):
        path, body = self.ask("gpt-6-luna", cost=0.0011)
        self.assertEqual(path, "/v1/responses")
        self.assertEqual(body, {
            "model": "gpt-6-luna", "max_output_tokens": 16000, "reasoning": {"effort": "medium"},
            "input": "THE PROMPT", "store": False,
        })

    def test_google_rate_limit_is_reported_at_once(self):
        self.server.refuse = True
        with self.assertRaisesRegex(judge.RateLimited, "500 requests per day") as caught:
            providers.load_judge("gemini-3.5-flash-lite").ask("THE PROMPT", call="x")
        self.assertEqual((caught.exception.seconds, len(self.server.requests)), (3380, 1))

    def test_the_name_of_the_key_is_kept_and_not_the_key(self):
        with mock.patch.dict(os.environ, {"GEMINI_FREE_API_KEY": "free-value"}):
            free = providers.load_judge("gemini-3.5-flash-lite", "GEMINI_FREE_API_KEY")
            free.ask("THE PROMPT", call="x")
        self.assertEqual((free.key_name, self.server.google_key), ("GEMINI_FREE_API_KEY", "free-value"))

    def test_the_usual_key_has_its_name(self):
        self.assertEqual(providers.load_judge("gemini-3.5-flash-lite").key_name, "GEMINI_API_KEY")

    def test_google(self):
        # 1000 input, and 100 + 1900 thinking tokens at the output price.
        path, body = self.ask("gemini-3.8-flash", cost=0.00075 + 0.0075)
        self.assertTrue(path.endswith("/interactions"), path)
        self.assertEqual(self.server.google_key, "test-value")
        self.assertEqual(body, {
            "model": "gemini-3.8-flash", "input": "THE PROMPT", "store": False,
            "generation_config": {"thinking_level": "medium", "max_output_tokens": 16000},
        })


class Prices(unittest.TestCase):
    def cost(self, name, day):
        settings = json.loads((providers.ROOT / "judges.json").read_text("utf-8"))[name]
        with mock.patch.dict(os.environ, {"KEY": "x"}), mock.patch.object(providers.RealJudge, "key_variable", "KEY"):
            real = providers.RealJudge(name, settings)
        usage = {"input_tokens": 1_000_000, "output_tokens": 1_000_000}
        return real.cost({"time": f"{day}T00:00:00+00:00", "usage": usage})

    def test_price_depends_on_the_day_of_the_answer(self):
        self.assertAlmostEqual(self.cost("gemini-3.8-flash", "2026-12-31"), 0.75 + 3.75)
        self.assertAlmostEqual(self.cost("gemini-3.8-flash", "2027-01-01"), 1.50 + 7.50)
        self.assertAlmostEqual(self.cost("gemini-3.5-flash-lite", "2027-01-01"), 0.30 + 2.50)

    def test_dearest_call(self):
        settings = {"max_tokens": 16000, "usd_per_million": [{"from": "2026-01-01", "input": 1, "output": 5}]}
        with mock.patch.dict(os.environ, {"KEY": "x"}), mock.patch.object(providers.RealJudge, "key_variable", "KEY"):
            self.assertAlmostEqual(providers.RealJudge("x", settings).max_cost("p" * 1000), 0.001 + 0.08)

    def test_no_price_is_an_error_not_zero(self):
        with self.assertRaisesRegex(ValueError, "no price"):
            self.cost("gemini-3.8-flash", "2026-11-30")


class Env(unittest.TestCase):
    def test_reads_keys_and_keeps_existing(self):
        with tempfile.TemporaryDirectory() as folder, mock.patch.dict(os.environ, {"JVT_A": "old"}):
            file = Path(folder) / ".env"
            file.write_text('# note\nJVT_A=new\nJVT_B = "two"\nJVT_C=\n', "utf-8")
            providers.load_env(file)
            self.assertEqual((os.environ["JVT_A"], os.environ["JVT_B"]), ("old", "two"))
            self.assertNotIn("JVT_C", os.environ)

    def test_other_key_is_never_replaced_by_the_usual_one(self):
        with mock.patch.dict(os.environ, {"GEMINI_API_KEY": "usual", "GEMINI_FREE_API_KEY": ""}):
            # The real .env must not fill in the empty variable.
            with mock.patch.object(providers, "load_env"), self.assertRaisesRegex(SystemExit, "GEMINI_FREE_API_KEY is empty"):
                providers.load_judge("gemini-3.5-flash-lite", "GEMINI_FREE_API_KEY")

    def test_missing_key_stops_before_any_call(self):
        with mock.patch.dict(os.environ, {"ANTHROPIC_API_KEY": ""}), self.assertRaisesRegex(SystemExit, "is empty"):
            providers.AnthropicJudge("x", {})


if __name__ == "__main__":
    unittest.main()
