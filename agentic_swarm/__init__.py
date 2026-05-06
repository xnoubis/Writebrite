"""Writebrite agentic swarm.

The wheel-and-shadow architecture maps Jung's eight cognitive functions onto
concrete editorial agents, then pairs each with its shadow counterpart for
adversarial critique. The swarm fans out 16 agents in parallel against a single
document and synthesizes their outputs into a unified multi-perspective review.
"""

from .functions import WHEEL_FUNCTIONS, SHADOW_FUNCTIONS, CognitiveFunction
from .agents import WheelAgent, ShadowAgent, AgentReview
from .orchestrator import SwarmOrchestrator, SwarmReport

__all__ = [
    "WHEEL_FUNCTIONS",
    "SHADOW_FUNCTIONS",
    "CognitiveFunction",
    "WheelAgent",
    "ShadowAgent",
    "AgentReview",
    "SwarmOrchestrator",
    "SwarmReport",
]
