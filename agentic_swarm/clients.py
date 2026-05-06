"""LLM client adapters for the swarm.

Two adapters ship in the package:

- `AnthropicClient`: thin wrapper over the official Anthropic SDK.
- `StubClient`: deterministic offline client used by tests and the demo when
  no API key is set. It returns valid JSON in the swarm's expected schema so
  the orchestrator and synthesis paths exercise end-to-end.
"""

from __future__ import annotations

import json
import os
import textwrap
from dataclasses import dataclass, field


@dataclass
class AnthropicClient:
    """Calls Claude via the Anthropic Python SDK.

    The SDK is imported lazily so that the package and demo work without it.
    """

    model: str = "claude-opus-4-7"
    max_tokens: int = 1500
    api_key: str | None = None

    def __post_init__(self) -> None:
        from anthropic import Anthropic  # imported lazily

        self._client = Anthropic(api_key=self.api_key or os.environ.get("ANTHROPIC_API_KEY"))

    def __call__(self, *, system: str, user: str) -> str:
        message = self._client.messages.create(
            model=self.model,
            max_tokens=self.max_tokens,
            system=system,
            messages=[{"role": "user", "content": user}],
        )
        parts = []
        for block in message.content:
            text = getattr(block, "text", None)
            if text:
                parts.append(text)
        return "".join(parts)


@dataclass
class StubClient:
    """Deterministic offline client.

    Returns a valid review JSON whose contents echo the requesting agent's
    function code and a few keywords lifted from the document. Good enough to
    exercise the orchestrator and synthesis paths without network calls.
    """

    keyword_count: int = 6

    def __call__(self, *, system: str, user: str) -> str:
        function_code = _detect_code(system)
        if function_code == "SYNTH":
            return self._synthesize(user)
        document = _extract_document(user)
        keywords = _keywords(document, self.keyword_count)
        review = {
            "function_code": function_code,
            "headline": f"[{function_code}] stub review of a {len(document)}-char document",
            "observations": [f"{function_code} notices: {kw}" for kw in keywords[:4]],
            "concerns": [f"{function_code} worries about: {kw}" for kw in keywords[4:6]],
            "suggestions": [
                f"{function_code} suggests tightening the section near '{keywords[0] if keywords else 'the opening'}'",
                f"{function_code} suggests reviewing the closing for {function_code} fit",
            ],
            "confidence": 0.6,
        }
        return json.dumps(review)

    def _synthesize(self, user: str) -> str:
        synthesis = {
            "axis_tensions": [
                {"axis": "intuition", "tension": "Ne and Ni* disagree on commitment to a single thesis."},
                {"axis": "sensing", "tension": "Si calls for consistency where Se* sees a present-moment fact being ignored."},
                {"axis": "thinking", "tension": "Te wants tighter structure; Ti* finds smuggled definitions."},
                {"axis": "feeling", "tension": "Fe optimizes for audience; Fi* asks who is being overruled."},
            ],
            "headline": "Stub synthesis: the document is structurally sound but underspecifies its primary commitment.",
            "top_actions": [
                {
                    "action": "Name the single thesis in the opening paragraph.",
                    "supporting_functions": ["Ni", "Te", "Fi"],
                    "dissenting_functions": ["Ne", "Ne*"],
                },
                {
                    "action": "Audit headings for purpose, remove ones that exist only for tidiness.",
                    "supporting_functions": ["Te", "Te*"],
                    "dissenting_functions": [],
                },
                {
                    "action": "Add one concrete present-moment fact in the wedge section.",
                    "supporting_functions": ["Se", "Se*"],
                    "dissenting_functions": ["Si"],
                },
                {
                    "action": "Read the closing aloud and cut performative value-statements.",
                    "supporting_functions": ["Fi", "Fi*"],
                    "dissenting_functions": ["Fe"],
                },
                {
                    "action": "Define every load-bearing term on first use.",
                    "supporting_functions": ["Ti", "Ti*"],
                    "dissenting_functions": [],
                },
            ],
            "confidence": 0.55,
        }
        return json.dumps(synthesis)


def _detect_code(system_prompt: str) -> str:
    if "synthesizer" in system_prompt.lower():
        return "SYNTH"
    head = system_prompt.splitlines()[0] if system_prompt else ""
    # Pattern: "You are the Ne (Extraverted Intuition) agent..."
    if "(" in head:
        prefix = head.split("(")[0]
        token = prefix.split("the", 1)[-1].strip()
        return token.split()[0] if token else "??"
    return "??"


def _extract_document(user_prompt: str) -> str:
    if "---" in user_prompt:
        parts = user_prompt.split("---")
        if len(parts) >= 3:
            return parts[1].strip()
    return user_prompt.strip()


def _keywords(text: str, count: int) -> list[str]:
    seen: dict[str, int] = {}
    for word in text.split():
        w = "".join(ch for ch in word.lower() if ch.isalpha())
        if len(w) < 5:
            continue
        seen[w] = seen.get(w, 0) + 1
    ranked = sorted(seen.items(), key=lambda kv: (-kv[1], kv[0]))
    return [w for w, _ in ranked[:count]]
