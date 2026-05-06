# Writebrite Agentic Swarm — Wheel & Shadow

A 16-agent editorial swarm built on Jung's eight cognitive functions and their
shadow counterparts. The swarm fans out against a single document, gathers
parallel critiques from sixteen distinct lenses, and synthesizes them into a
unified multi-perspective review.

## The wheel

| Code | Function | Role |
|---|---|---|
| Ne | Extraverted Intuition | Possibilities |
| Ni | Introverted Intuition | Vision |
| Se | Extraverted Sensing | Action |
| Si | Introverted Sensing | Memory |
| Te | Extraverted Thinking | Logic-Out |
| Ti | Introverted Thinking | Logic-In |
| Fe | Extraverted Feeling | Harmony |
| Fi | Introverted Feeling | Authenticity |

## The shadow

Each wheel function has an opposite-attitude counterpart on the same axis.
The shadow agent reads its conscious partner's review and surfaces the blind
spot that lens creates by definition.

| Conscious | Shadow | Axis | Shadow role |
|---|---|---|---|
| Ne | Ni* | intuition | Refused Pattern |
| Ni | Ne* | intuition | Refused Possibility |
| Se | Si* | sensing | Refused Memory |
| Si | Se* | sensing | Refused Reality |
| Te | Ti* | thinking | Refused Reasoning |
| Ti | Te* | thinking | Refused Structure |
| Fe | Fi* | feeling | Refused Authenticity |
| Fi | Fe* | feeling | Refused Harmony |

## How it runs

```
document
   │
   ├──► [Ne][Ni][Se][Si][Te][Ti][Fe][Fi]   (parallel wheel)
   │            │
   │            ▼
   ├──► [Ni*][Ne*][Si*][Se*][Ti*][Te*][Fi*][Fe*]   (parallel shadow, each with its partner's review)
   │            │
   │            ▼
   └──►   synthesizer  ──►  unified multi-perspective report
```

## Usage

### Offline (stub backend, no API key)

```bash
cd agentic_swarm
python demo.py --document ../Together
```

### Live (Anthropic backend)

```bash
export ANTHROPIC_API_KEY=sk-ant-...
pip install anthropic
python demo.py --document ../Together --backend anthropic --model claude-opus-4-7
```

### Programmatic

```python
from agentic_swarm import SwarmOrchestrator
from agentic_swarm.clients import AnthropicClient

client = AnthropicClient(model="claude-opus-4-7")
swarm = SwarmOrchestrator(client=client, parallel=True)
report = swarm.run(document_text)

print(report.synthesis["headline"])
for action in report.synthesis["top_actions"]:
    print("-", action["action"])
```

## Layout

```
agentic_swarm/
├── __init__.py        public re-exports
├── functions.py       8 wheel + 8 shadow CognitiveFunction definitions
├── prompts.py         system prompts and the JSON output schema
├── agents.py          WheelAgent, ShadowAgent, AgentReview
├── orchestrator.py    SwarmOrchestrator, SwarmReport
├── clients.py         AnthropicClient, StubClient
├── demo.py            CLI runner
└── README.md          this file
```

## Design notes

- Agents return strict JSON so the synthesizer can compose them without prose
  parsing. `_coerce_json` tolerates code-fenced output.
- Parallelism is thread-pool I/O fanout, since each agent call is one HTTP
  round-trip. Pass `parallel=False` for the artifact runtime.
- Shadow agents see their conscious partner's review, not the other way
  around. Conscious lenses stay clean; shadows stay adversarial.
- The synthesizer is told **not** to average. Disagreement between a function
  and its shadow is the whole point — preserving that tension is the report's
  unique value.
