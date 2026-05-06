"""SwarmOrchestrator: fans out wheel + shadow agents and synthesizes a report.

The orchestrator runs the eight wheel agents in parallel against the document,
then runs each shadow agent with access to its conscious counterpart's review
(also in parallel), and finally calls one synthesizer to produce a unified
multi-perspective report.

The default executor uses a thread pool because each agent call is I/O-bound
(an HTTP call to a model). For Claude artifact deployment, a serial executor
is provided — `window.claude.complete` is single-flight inside a sandboxed
iframe and parallelism there is illusory.
"""

from __future__ import annotations

import json
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field
from typing import Callable

from .agents import AgentReview, LLMClient, ShadowAgent, WheelAgent
from .functions import (
    SHADOW_FUNCTIONS,
    WHEEL_FUNCTIONS,
    CognitiveFunction,
    function_by_code,
)
from .prompts import SYNTHESIS_PROMPT


@dataclass
class SwarmReport:
    wheel_reviews: dict[str, AgentReview]
    shadow_reviews: dict[str, AgentReview]
    synthesis: dict
    raw_synthesis: str = ""

    def as_dict(self) -> dict:
        return {
            "wheel_reviews": {k: v.as_dict() for k, v in self.wheel_reviews.items()},
            "shadow_reviews": {k: v.as_dict() for k, v in self.shadow_reviews.items()},
            "synthesis": self.synthesis,
        }

    def to_json(self, indent: int = 2) -> str:
        return json.dumps(self.as_dict(), indent=indent)


@dataclass
class SwarmOrchestrator:
    client: LLMClient
    parallel: bool = True
    max_workers: int = 8

    def run(self, document: str) -> SwarmReport:
        wheel_reviews = self._run_wheel(document)
        shadow_reviews = self._run_shadow(document, wheel_reviews)
        synthesis_raw, synthesis = self._synthesize(wheel_reviews, shadow_reviews)
        return SwarmReport(
            wheel_reviews=wheel_reviews,
            shadow_reviews=shadow_reviews,
            synthesis=synthesis,
            raw_synthesis=synthesis_raw,
        )

    def _run_wheel(self, document: str) -> dict[str, AgentReview]:
        agents = [WheelAgent(function=fn, client=self.client) for fn in WHEEL_FUNCTIONS]
        results = self._fanout(lambda a: (a.function.code, a.review(document)), agents)
        return dict(results)

    def _run_shadow(
        self, document: str, wheel_reviews: dict[str, AgentReview]
    ) -> dict[str, AgentReview]:
        agents = []
        for fn in SHADOW_FUNCTIONS:
            partner = function_by_code(fn.shadow_code)
            agents.append(
                ShadowAgent(
                    function=fn,
                    partner_code=partner.code,
                    client=self.client,
                )
            )

        def run_one(agent: ShadowAgent) -> tuple[str, AgentReview]:
            partner_review = wheel_reviews.get(agent.partner_code)
            return agent.function.code, agent.review(document, partner_review)

        return dict(self._fanout(run_one, agents))

    def _fanout(self, fn: Callable, items: list):
        if not self.parallel or len(items) <= 1:
            return [fn(x) for x in items]
        with ThreadPoolExecutor(max_workers=self.max_workers) as pool:
            return list(pool.map(fn, items))

    def _synthesize(
        self,
        wheel_reviews: dict[str, AgentReview],
        shadow_reviews: dict[str, AgentReview],
    ) -> tuple[str, dict]:
        payload = {
            "wheel": {k: v.as_dict() for k, v in wheel_reviews.items()},
            "shadow": {k: v.as_dict() for k, v in shadow_reviews.items()},
        }
        user = (
            "Sixteen reviews of the same document follow as JSON. Integrate them.\n\n"
            + json.dumps(payload, indent=2)
        )
        raw = self.client(system=SYNTHESIS_PROMPT, user=user)
        return raw, _safe_json(raw)


def _safe_json(text: str) -> dict:
    text = text.strip()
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
