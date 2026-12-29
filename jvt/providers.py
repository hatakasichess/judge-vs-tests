"""Real judges. The SDKs are imported only here, so that reports and tests work without them."""
from __future__ import annotations

import datetime
import json
import os
from pathlib import Path

from .judge import RateLimited, Reply
from .problems import ROOT


def load_env(path: Path = ROOT / ".env") -> None:
    """Reads KEY=value lines. Variables that are already set win."""
    if not path.exists():
        return
    for line in path.read_text("utf-8-sig").splitlines():
        name, separator, value = line.strip().partition("=")
        value = value.strip().strip("\"'")
        if separator and value and not name.startswith("#") and not os.environ.get(name.strip()):
            os.environ[name.strip()] = value


def price_on(name: str, settings: dict, day: str) -> dict:
    prices = [price for price in settings["usd_per_million"] if price["from"] <= day]
    if not prices:
        raise ValueError(f"judges.json has no price of {name} for {day}")
    return max(prices, key=lambda price: price["from"])


def without_signatures(value):
    """Drop the opaque signatures of thinking blocks: raw answers are published, and nobody can check what is in them."""
    if isinstance(value, dict):
        return {key: without_signatures(item) for key, item in value.items() if key != "signature"}
    if isinstance(value, list):
        return [without_signatures(item) for item in value]
    return value


class RealJudge:
    is_fake = False
    key_variable = ""

    def __init__(self, name: str, settings: dict):
        self.name = name
        self.settings = settings
        self.key_name = self.key_variable
        if not os.environ.get(self.key_variable):
            raise SystemExit(f"{self.key_variable} is empty. Put the key in .env (see .env.example).")

    def cost(self, record: dict) -> float:
        """US dollars for one stored answer, at the list price on its day (UTC). Ignores cache discounts.

        Thinking tokens are part of `output_tokens` for every provider.
        """
        price = self.price(record["time"][:10])
        usage = record["usage"]
        return (
            usage.get("input_tokens", 0) * price["input"] + usage.get("output_tokens", 0) * price["output"]
        ) / 1_000_000

    def max_cost(self, prompt: str) -> float:
        """The most that one call can cost now: a token per byte of the prompt, and the longest allowed answer."""
        price = self.price(datetime.datetime.now(datetime.timezone.utc).date().isoformat())
        return (len(prompt.encode("utf-8")) * price["input"] + self.settings["max_tokens"] * price["output"]) / 1_000_000

    def price(self, day: str) -> dict:
        return price_on(self.name, self.settings, day)


class AnthropicJudge(RealJudge):
    key_variable = "ANTHROPIC_API_KEY"

    def __init__(self, name: str, settings: dict):
        super().__init__(name, settings)
        import anthropic

        self.client = anthropic.Anthropic()

    def ask(self, prompt: str, call: str) -> Reply:
        response = self.client.messages.create(
            model=self.settings["model"],
            max_tokens=self.settings["max_tokens"],
            output_config={"effort": self.settings["effort"]},
            messages=[{"role": "user", "content": prompt}],
        )
        text = "".join(block.text for block in response.content if block.type == "text")
        raw = without_signatures(response.model_dump(mode="json"))
        return Reply(text, response.model, raw["usage"], raw)


class OpenAIJudge(RealJudge):
    key_variable = "OPENAI_API_KEY"

    def __init__(self, name: str, settings: dict):
        super().__init__(name, settings)
        import openai

        self.client = openai.OpenAI()

    def ask(self, prompt: str, call: str) -> Reply:
        response = self.client.responses.create(
            model=self.settings["model"],
            max_output_tokens=self.settings["max_tokens"],
            reasoning={"effort": self.settings["effort"]},
            input=prompt,
            store=False,
        )
        raw = without_signatures(response.model_dump(mode="json"))
        return Reply(response.output_text, response.model, raw["usage"] or {}, raw)


class GoogleJudge(RealJudge):
    key_variable = "GEMINI_API_KEY"

    def __init__(self, name: str, settings: dict):
        super().__init__(name, settings)
        from google import genai

        # Passed by hand, because the SDK would prefer GOOGLE_API_KEY if that is set too.
        # After "429, try again in an hour" the SDK would sleep for that hour without a word. So 429 is not retried here but
        # handed to collect(), which says that it waits. The other codes are those that the SDK retries by default.
        retry = genai.types.HttpRetryOptions(http_status_codes=[408, 500, 502, 503, 504, 529])
        self.client = genai.Client(api_key=os.environ[self.key_variable],
                                   http_options=genai.types.HttpOptions(retry_options=retry))

    def ask(self, prompt: str, call: str) -> Reply:
        try:
            response = self.client.interactions.create(
                model=self.settings["model"],
                input=prompt,
                generation_config={
                    "thinking_level": self.settings["effort"],
                    "max_output_tokens": self.settings["max_tokens"],
                },
                store=False,
            )
        except Exception as error:
            if getattr(error, "status_code", None) != 429:
                raise
            seconds = error.response.headers.get("retry-after", "")
            # Half a minute more, in case the two clocks differ.
            raise RateLimited(30 + (float(seconds) if seconds.isdigit() else 60), str(error)) from error
        raw = without_signatures(response.model_dump(mode="json"))
        tokens = raw.get("usage") or {}
        # Google counts thinking apart from the output, but charges it as output.
        thinking = tokens.get("total_thought_tokens") or 0
        usage = {
            "input_tokens": tokens.get("total_input_tokens") or 0,
            "output_tokens": (tokens.get("total_output_tokens") or 0) + thinking,
            "thinking_tokens": thinking,
        }
        return Reply(response.output_text or "", raw.get("model") or self.settings["model"], usage, raw)


PROVIDERS = {"anthropic": AnthropicJudge, "openai": OpenAIJudge, "google": GoogleJudge}


def judge_settings(name: str) -> dict:
    judges = json.loads((ROOT / "judges.json").read_text("utf-8"))
    if name not in judges:
        raise SystemExit(f"Unknown judge {name}. In judges.json: {', '.join(judges)}")
    return judges[name]


def load_judge(name: str, key_variable: str | None = None) -> RealJudge:
    """`key_variable` takes the key from another variable. If that one is empty, it stops and does not use the usual key."""
    settings = judge_settings(name)
    load_env()
    provider = PROVIDERS[settings["provider"]]
    if key_variable is None:
        return provider(name, settings)
    key = os.environ.get(key_variable)
    if not key:
        raise SystemExit(f"{key_variable} is empty. Put the key in .env (see .env.example).")
    os.environ[provider.key_variable] = key
    judge = provider(name, settings)
    judge.key_name = key_variable
    return judge
