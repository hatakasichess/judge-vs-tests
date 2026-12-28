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


class Handler(BaseHTTPRequestHandler):
    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        self.server.requests.append((self.path, body))
        answer = json.dumps(ANTHROPIC if self.path.endswith("/messages") else OPENAI).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(answer)))
        self.end_headers()
        self.wfile.write(answer)

    def log_message(self, *arguments):
        pass


@unittest.skipUnless(importlib.util.find_spec("anthropic") and importlib.util.find_spec("openai"), "SDKs not installed")
class Providers(unittest.TestCase):
    def setUp(self):
        self.server = HTTPServer(("127.0.0.1", 0), Handler)
        self.server.requests = []
        threading.Thread(target=self.server.serve_forever, daemon=True).start()
        self.addCleanup(self.server.server_close)
        self.addCleanup(self.server.shutdown)
        url = f"http://127.0.0.1:{self.server.server_port}"
        variables = {"ANTHROPIC_BASE_URL": url, "OPENAI_BASE_URL": f"{url}/v1",
                     "ANTHROPIC_API_KEY": "test-value", "OPENAI_API_KEY": "test-value"}
        patch = mock.patch.dict(os.environ, variables)
        patch.start()
        self.addCleanup(patch.stop)

    def ask(self, name):
        real = providers.load_judge(name)
        reply = real.ask("THE PROMPT", call="free-slots/a secret")
        self.assertEqual(judge.parse_verdict(reply.text), "accept")
        self.assertAlmostEqual(real.cost(reply.usage), 0.0011)
        json.dumps(reply.raw)
        (path, body), = self.server.requests
        self.assertNotIn("secret", json.dumps(body))
        return path, body

    def test_anthropic(self):
        path, body = self.ask("claude-haiku-5.5")
        self.assertEqual(path, "/v1/messages")
        self.assertEqual(body, {
            "model": "claude-haiku-5-5", "max_tokens": 16000, "output_config": {"effort": "medium"},
            "messages": [{"role": "user", "content": "THE PROMPT"}],
        })

    def test_openai(self):
        path, body = self.ask("gpt-6-luna")
        self.assertEqual(path, "/v1/responses")
        self.assertEqual(body, {
            "model": "gpt-6-luna", "max_output_tokens": 16000, "reasoning": {"effort": "medium"},
            "input": "THE PROMPT", "store": False,
        })


class Env(unittest.TestCase):
    def test_reads_keys_and_keeps_existing(self):
        with tempfile.TemporaryDirectory() as folder, mock.patch.dict(os.environ, {"JVT_A": "old"}):
            file = Path(folder) / ".env"
            file.write_text('# note\nJVT_A=new\nJVT_B = "two"\nJVT_C=\n', "utf-8")
            providers.load_env(file)
            self.assertEqual((os.environ["JVT_A"], os.environ["JVT_B"]), ("old", "two"))
            self.assertNotIn("JVT_C", os.environ)

    def test_missing_key_stops_before_any_call(self):
        with mock.patch.dict(os.environ, {"ANTHROPIC_API_KEY": ""}), self.assertRaisesRegex(SystemExit, "is empty"):
            providers.AnthropicJudge("x", {})


if __name__ == "__main__":
    unittest.main()
