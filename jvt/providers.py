"""Real judges. The SDKs are imported only here, so that reports and tests work without them."""
from __future__ import annotations

import json
import os
from pathlib import Path

from .judge import Reply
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


class RealJudge:
    is_fake = False
    key_variable = ""

    def __init__(self, name: str, settings: dict):
        self.name = name
        self.settings = settings
        if not os.environ.get(self.key_variable):
            raise SystemExit(f"{self.key_variable} is empty. Put the key in .env (see .env.example).")

    def cost(self, usage: dict) -> float:
        """US dollars at the list prices in judges.json. Ignores cache discounts."""
        return (
            usage.get("input_tokens", 0) * self.settings["usd_per_million_input"]
            + usage.get("output_tokens", 0) * self.settings["usd_per_million_output"]
        ) / 1_000_000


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
        raw = response.model_dump(mode="json")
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
        raw = response.model_dump(mode="json")
        return Reply(response.output_text, response.model, raw["usage"] or {}, raw)


PROVIDERS = {"anthropic": AnthropicJudge, "openai": OpenAIJudge}


def load_judge(name: str) -> RealJudge:
    judges = json.loads((ROOT / "judges.json").read_text("utf-8"))
    if name not in judges:
        raise SystemExit(f"Unknown judge {name}. In judges.json: {', '.join(judges)}")
    load_env()
    return PROVIDERS[judges[name]["provider"]](name, judges[name])
