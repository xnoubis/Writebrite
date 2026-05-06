"""The eight Jungian cognitive functions and their shadow counterparts.

Each function is one editorial perspective on a document. The wheel covers the
conscious lenses (what the writer is doing on purpose). The shadow covers what
the writer is refusing or unable to see — the same axis, opposite attitude.

Wheel pairs (function ↔ shadow):
    Ne ↔ Ni        possibility-out / pattern-in
    Ni ↔ Ne        pattern-in / possibility-out
    Se ↔ Si        present-out / memory-in
    Si ↔ Se        memory-in / present-out
    Te ↔ Ti        logic-out / logic-in
    Ti ↔ Te        logic-in / logic-out
    Fe ↔ Fi        harmony-out / authenticity-in
    Fi ↔ Fe        authenticity-in / harmony-out

The shadow of a function is its same axis under the opposite attitude. The
shadow agent's job is to surface what the conscious agent has dismissed or
suppressed.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class CognitiveFunction:
    code: str
    name: str
    attitude: str
    axis: str
    role: str
    question: str
    shadow_code: str

    def label(self) -> str:
        return f"{self.code} ({self.name})"


WHEEL_FUNCTIONS: tuple[CognitiveFunction, ...] = (
    CognitiveFunction(
        code="Ne",
        name="Extraverted Intuition",
        attitude="extraverted",
        axis="intuition",
        role="Possibilities",
        question="What else could this be? What unseen options are adjacent?",
        shadow_code="Ni",
    ),
    CognitiveFunction(
        code="Ni",
        name="Introverted Intuition",
        attitude="introverted",
        axis="intuition",
        role="Vision",
        question="What is the deepest single pattern? Where is this converging?",
        shadow_code="Ne",
    ),
    CognitiveFunction(
        code="Se",
        name="Extraverted Sensing",
        attitude="extraverted",
        axis="sensing",
        role="Action",
        question="What is concretely happening right now? What's missing from the room?",
        shadow_code="Si",
    ),
    CognitiveFunction(
        code="Si",
        name="Introverted Sensing",
        attitude="introverted",
        axis="sensing",
        role="Memory",
        question="Does this contradict what we said before? What detail are we losing?",
        shadow_code="Se",
    ),
    CognitiveFunction(
        code="Te",
        name="Extraverted Thinking",
        attitude="extraverted",
        axis="thinking",
        role="Logic-Out",
        question="Is the structure efficient? Does the order serve the goal?",
        shadow_code="Ti",
    ),
    CognitiveFunction(
        code="Ti",
        name="Introverted Thinking",
        attitude="introverted",
        axis="thinking",
        role="Logic-In",
        question="Is the internal reasoning sound? Are the definitions precise?",
        shadow_code="Te",
    ),
    CognitiveFunction(
        code="Fe",
        name="Extraverted Feeling",
        attitude="extraverted",
        axis="feeling",
        role="Harmony",
        question="How will the audience feel? What social register does this hit?",
        shadow_code="Fi",
    ),
    CognitiveFunction(
        code="Fi",
        name="Introverted Feeling",
        attitude="introverted",
        axis="feeling",
        role="Authenticity",
        question="Does this sound like the author? Where does the voice flatten?",
        shadow_code="Fe",
    ),
)


SHADOW_FUNCTIONS: tuple[CognitiveFunction, ...] = (
    CognitiveFunction(
        code="Ni*",
        name="Shadow Introverted Intuition",
        attitude="introverted",
        axis="intuition",
        role="Refused Pattern",
        question="What single pattern is the writer refusing to commit to?",
        shadow_code="Ne",
    ),
    CognitiveFunction(
        code="Ne*",
        name="Shadow Extraverted Intuition",
        attitude="extraverted",
        axis="intuition",
        role="Refused Possibility",
        question="What alternative reading is being suppressed by the chosen vision?",
        shadow_code="Ni",
    ),
    CognitiveFunction(
        code="Si*",
        name="Shadow Introverted Sensing",
        attitude="introverted",
        axis="sensing",
        role="Refused Memory",
        question="Which prior commitment is the writer pretending not to have made?",
        shadow_code="Se",
    ),
    CognitiveFunction(
        code="Se*",
        name="Shadow Extraverted Sensing",
        attitude="extraverted",
        axis="sensing",
        role="Refused Reality",
        question="What concrete fact about right now is the writer ignoring?",
        shadow_code="Si",
    ),
    CognitiveFunction(
        code="Ti*",
        name="Shadow Introverted Thinking",
        attitude="introverted",
        axis="thinking",
        role="Refused Reasoning",
        question="Where is a definition smuggled in without being earned?",
        shadow_code="Te",
    ),
    CognitiveFunction(
        code="Te*",
        name="Shadow Extraverted Thinking",
        attitude="extraverted",
        axis="thinking",
        role="Refused Structure",
        question="Where is structure imposed for tidiness rather than purpose?",
        shadow_code="Ti",
    ),
    CognitiveFunction(
        code="Fi*",
        name="Shadow Introverted Feeling",
        attitude="introverted",
        axis="feeling",
        role="Refused Authenticity",
        question="Where is the writer performing a value they don't actually hold?",
        shadow_code="Fe",
    ),
    CognitiveFunction(
        code="Fe*",
        name="Shadow Extraverted Feeling",
        attitude="extraverted",
        axis="feeling",
        role="Refused Harmony",
        question="Whose feelings is the writer ignoring to keep their own thesis?",
        shadow_code="Fi",
    ),
)


def function_by_code(code: str) -> CognitiveFunction:
    for f in WHEEL_FUNCTIONS + SHADOW_FUNCTIONS:
        if f.code == code:
            return f
    raise KeyError(code)
