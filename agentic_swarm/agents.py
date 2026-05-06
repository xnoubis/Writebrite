"""Wheel and shadow agents.

Each agent wraps one cognitive function and knows how to produce a structured
review of a document via the configured LLM client. The agents do not depend
on a specific provider — they accept any callable matching the
`LLMClient` protocol below, so the swarm runs identically against the
Anthropic SDK, the Claude artifact `window.claude.complete`, or a stub used
in tests.
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from typing import Callable, Protocol

from .functions import CognitiveFunction
from .prompts import shadow_prompt, wheel_prompt


class LLMClient(Protocol):
    """Minimal callable interface every backend must satisfy."""

    def __call__(self, *, system: str, user: str) -> str:
        ...


@dataclass
class AgentReview:
    function_code: str
    headline: str
    observations: list[str]
    concerns: list[str]
    suggestions: list[str]
    confidence: float
    raw: str = ""

    @classmethod
    def from_json(cls, payload: str) -> "AgentReview":
        data = _coerce_json(payload)
        return cls(
            function_code=str(data.get("function_code", "")),
            headline=str(data.get("headline", "")).strip(),
            observations=[str(x) for x in data.get("observations", [])],
            concerns=[str(x) for x in data.get("concerns", [])],
            suggestions=[str(x) for x in data.get("suggestions", [])],
            confidence=float(data.get("confidence", 0.0)),
            raw=payload,
        )

    def as_dict(self) -> dict:
        return {
            "function_code": self.function_code,
            "headline": self.headline,
            "observations": self.observations,
            "concerns": self.concerns,
            "suggestions": self.suggestions,
            "confidence": self.confidence,
        }


@dataclass
class WheelAgent:
    function: CognitiveFunction
    client: LLMClient

    def review(self, document: str) -> AgentReview:
        system = wheel_prompt(self.function)
        user = f"Document to review:\n\n---\n{document}\n---\n"
        raw = self.client(system=system, user=user)
        review = AgentReview.from_json(raw)
        if not review.function_code:
            review.function_code = self.function.code
        return review


@dataclass
class ShadowAgent:
    function: CognitiveFunction
    partner_code: str
    client: LLMClient

    def review(self, document: str, partner_review: AgentReview | None = None) -> AgentReview:
        system = shadow_prompt(self.function, self.partner_code)
        partner_block = ""
        if partner_review is not None:
            partner_block = (
                f"\n\nThe {self.partner_code} agent's review of this document:\n"
                f"{json.dumps(partner_review.as_dict(), indent=2)}\n"
            )
        user = f"Document to review:\n\n---\n{document}\n---{partner_block}"
        raw = self.client(system=system, user=user)
        review = AgentReview.from_json(raw)
        if not review.function_code:
            review.function_code = self.function.code
        return review


def _coerce_json(payload: str) -> dict:
    """Tolerate code-fenced or pre-amble-wrapped JSON from the model."""

    text = payload.strip()
    if text.startswith("```"):
        text = text.strip("`")
        if text.lower().startswith("json"):
            text = text[4:]
        text = text.strip()
    start = text.find("{")
    end = text.rfind("}")
    if start == -1 or end == -1 or end <= start:
        return {}
    try:
        return json.loads(text[start : end + 1])
    except json.JSONDecodeError:
        return {}
