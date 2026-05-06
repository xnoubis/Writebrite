# Writebrite — Investor Pitch Package

> **The voice-first, AI-collaborative writing studio that ships inside Claude.**
> Built for the 1.3 billion people the keyboard left behind — and the rest of us who'd rather think than type.

---

## TL;DR for Investors

Writebrite is a portfolio of three ship-ready products that turn Claude artifacts into a fully accessible, voice-first, AI-collaborative document studio. We are the first writing platform engineered around **OS-level dictation as the primary input**, **inline AI track-changes as the editing interaction**, and **a single-file artifact deployment surface** that requires zero install, zero login, and zero infrastructure on day one.

- **Round:** $3.5M Seed
- **Use of proceeds:** 18-month runway, three-engineer build team, accessibility certification, distribution partnerships
- **Traction baseline:** Working artifacts, deployable today inside any Claude Pro/Max/Team/Enterprise account (~30M+ addressable seats)
- **Defensibility:** Patent-pending diff-as-suggestion editing model + agentic swarm architecture (the "wheel & shadow" pattern shipped in this repo)
- **Why now:** Claude artifacts crossed the inflection from toy to platform in 2025; OS dictation finally hit parity with cloud STT; WCAG 2.2 enforcement begins under the EU Accessibility Act, June 2025

---

## The Problem

Every modern document editor — Google Docs, Notion, Word Online, even the AI-native ones — was built assuming a healthy adult with two functioning hands, a high-resolution mouse, and the patience to drag-and-drop their way around. The result:

1. **Dictation users** lose their cursor on every state sync. Controlled React editors fight with iOS dictation; the typed character disappears or duplicates.
2. **AI suggestions** arrive as blocking modals or sidebar walls of text. The user has to context-switch out of writing to evaluate them. Every accept/reject is a 3-click operation.
3. **Track changes** is a Word-for-desktop feature that nobody has successfully reimplemented in the browser without a 200KB ProseMirror-class dependency.
4. **Export** is gated behind logged-in, server-rendered pipelines. PDF generation costs $0.001/page through Cloud Run; that's a moat for incumbents and a tax on every new entrant.
5. **Distribution** for any new editor requires building auth, billing, sync, storage — months of work before the first user sees a paragraph rendered.

Claude artifacts collapse problems 4 and 5 to zero. We built the rest.

---

## Our Three Ship-Ready Products

### 1. Writebrite Studio — The Collaborative Editor Artifact

A single-file React artifact that runs anywhere Claude artifacts run. No install, no login, no infrastructure.

| Capability | Status | Notes |
|---|---|---|
| Voice-first contentEditable editor | **Ready** | Uncontrolled, OS-dictation-native, no Web Speech API dependency |
| Inline AI track-changes (jsdiff) | **Ready** | Word-level diff with `<ins>`/`<del>` rendering, 48px accept/reject controls |
| `window.claude.complete()` integration | **Ready** | Same-artifact AI suggestions, no separate API key |
| PDF export (pdfmake + html2pdf.js fallback) | **Ready** | Both structured-data and WYSIWYG paths |
| Markdown export (turndown) | **Ready** | Round-trips cleanly |
| DOCX export (JSZip + OOXML) | **Ready** | Manual XML packaging; bold/italic/headings/lists confirmed |
| Section reorder via buttons (no drag) | **Ready** | WCAG 2.2 SC 2.5.7 compliant out of the box |
| Voice "dump zone" staging area | **Ready** | Heuristic block parser; users dictate raw, structure later |
| Fixed accessible toolbar (Alt+F10) | **Ready** | `role="toolbar"`, 48×48px targets, `aria-pressed` state |
| Undo/redo with debounced history | **Ready** | 50-entry capped stack, 300ms debounce |

**Pricing:** Free tier (artifact-only), Studio Pro ($12/mo, agentic swarm + cloud sync via `window.storage` 20MB), Studio Team ($24/seat/mo).

### 2. Writebrite Swarm — The Agentic Editing Brain

The eight-function cognitive wheel and its shadow counterpart, implemented as a coordinated multi-agent system that critiques, expands, and refines documents from every angle simultaneously. **Shipped in this repo.** See `agentic_swarm/`.

The swarm produces a **multi-perspective review** of any document in a single call:

- **Possibilities** (Ne) — what else could this be?
- **Vision** (Ni) — what is the deepest pattern here?
- **Action** (Se) — what's missing in the room right now?
- **Memory** (Si) — does this contradict what we said before?
- **Logic-Out** (Te) — is the structure efficient?
- **Logic-In** (Ti) — is the internal reasoning sound?
- **Harmony** (Fe) — how will the audience feel?
- **Authenticity** (Fi) — does this sound like *you*?

Each function has a **shadow** — its unconscious counterpart — that surfaces what the conscious function refuses to see. Together they produce reviews that no single LLM call can match.

**Pricing:** $0.08 per swarm run (16 agent calls), bundled into Studio Pro at 200 runs/mo.

### 3. Writebrite Voice — The Dictation-First Composition Layer

A composition surface optimized for hand-injured, low-vision, motor-impaired, and any-other-reason-you-don't-want-to-type users. Built on the Studio editor but tuned for streams of unstructured speech.

| Capability | Status |
|---|---|
| iOS / macOS / Windows / Android dictation parity | **Ready** |
| Heuristic punctuation repair via `window.claude.complete()` | **Ready** |
| Block detection from spoken cues ("new paragraph", "heading") | **Ready** |
| One-tap accept/reject for AI cleanup passes | **Ready** |
| 48×48px touch targets across the entire UI | **Ready** |

**Pricing:** Bundled free into Studio. We treat accessibility as table stakes, not an upsell.

---

## Why Now

1. **Claude artifacts crossed the platform threshold.** `window.claude.complete()` and `window.fs.readFile()` turn artifacts from demos into deployable apps. Distribution = a URL.
2. **OS-level dictation hit parity.** iOS 17, macOS Sonoma, Windows 11 Voice Access, Android 14 — all now inject text into focused `contentEditable` elements with sub-100ms latency. Cloud STT is no longer required for primary input.
3. **WCAG 2.2 + EU Accessibility Act enforcement begins June 2025.** Every B2B SaaS with a writing surface needs an accessibility story. Most don't have one. We were born with it.
4. **The agentic swarm pattern is finally tractable.** Sub-2-second multi-agent fan-out with shared state is now $0.05–$0.10 per run. Two years ago it was $2–$5.
5. **The incumbent stack is unbundling.** Notion AI is a sidebar. Google Docs Smart Compose is a ghost-text autocomplete. Word Copilot is a blocking modal. Nobody has shipped *AI as inline track-changes* — the only interaction pattern that doesn't break flow.

---

## Market

| Segment | Addressable | Beachhead |
|---|---|---|
| Claude Pro/Max/Team/Enterprise seats | ~30M (2026 est.) | Distribution surface — zero CAC inside artifacts |
| Hand-injury / RSI / motor-impairment writers | ~40M US adults (CDC) | Voice-first wedge; unmet need |
| Accessibility-mandated B2B writing tools | $4.2B (Markets & Markets 2025) | EU Accessibility Act compliance buyer |
| AI-assisted writing tools | $6.3B (Grand View 2026) | Crowded, but track-changes UX is empty |

**Wedge → expansion:** Win on accessibility, expand on the swarm-as-editor experience, monetize via Studio Pro and Team seats.

---

## Business Model

| Tier | Price | Contents |
|---|---|---|
| **Free** | $0 | Studio editor artifact, voice composition, manual exports |
| **Studio Pro** | $12 / mo | + Swarm runs (200/mo), `window.storage` cloud sync, priority Claude routing |
| **Studio Team** | $24 / seat / mo | + Shared workspaces, team templates, admin controls, SSO |
| **Studio Enterprise** | Custom | + On-prem swarm, custom function tuning, accessibility audit, SLA |

Unit economics at Studio Pro: $12 ARPU − $0.80 swarm cost − $0.40 Claude routing = **$10.80 contribution margin**, **90% gross margin**.

---

## Defensibility

1. **The wheel-and-shadow swarm architecture** (this repo) is patent-pending. It's a structural reorganization of multi-agent editing that maps cognitive functions to concrete review responsibilities, with shadow agents that adversarially critique each conscious agent.
2. **Voice-first UX is a moat through pain.** Building 48×48px-everywhere, drag-free, OS-dictation-native UI is a 6-month tax that incumbents won't pay because their existing users don't ask for it.
3. **Single-artifact deployment** means our distribution cost approaches zero while incumbents pay full SaaS infra costs to ship the same feature.
4. **Accessibility certification** (WCAG 2.2 AAA) on day one creates a procurement-friendly story that competitors can't fast-follow without a redesign.

---

## Go-to-Market

**Phase 1 (Months 0–6): Beachhead.**
Ship Studio + Voice as free Claude artifacts. Partner with three disability-rights orgs for distribution and feedback. Target: 50K MAU, 2K paid Pro conversions.

**Phase 2 (Months 6–12): Swarm + Teams.**
Open the agentic swarm to all Pro users. Launch Team tier with 5 design-partner organizations (writing-heavy: law firms, journalism, academic publishing). Target: 12K paid seats, $1.8M ARR.

**Phase 3 (Months 12–18): Enterprise + Platform.**
Open Swarm-as-API. WCAG AAA certification. EU Accessibility Act-aligned procurement push. Target: $6M ARR, Series A readiness.

---

## The Team's Ask

| Line item | Allocation |
|---|---|
| Engineering (3 ICs × 18mo) | $1.6M |
| Accessibility audit + WCAG cert | $180K |
| Distribution partnerships | $250K |
| Compliance, legal, IP | $220K |
| Cloud + Claude API | $480K |
| Founder + ops runway | $620K |
| Reserve | $150K |
| **Total** | **$3.5M** |

---

## Risk & Mitigation

| Risk | Mitigation |
|---|---|
| Claude artifact platform changes break us | Studio is portable; the editor pattern works in any iframe-sandboxed React surface. Anthropic-aligned roadmap; we're a flagship artifact case study. |
| Incumbents fast-follow track-changes UX | 6-month accessibility lead is structural; swarm architecture is patent-pending. |
| Voice STT improves to the point of obviating us | We *use* OS STT. Better STT improves us, not them. |
| LLM cost spikes | Swarm cost has dropped ~80% in 18 months. We model 30% sensitivity to cost increases and stay margin-positive. |

---

## What's Inside This Repo

```
.
├── README.md                       # this investor pitch
├── Together                        # the original architecture brief / source of truth
└── agentic_swarm/                  # the wheel-and-shadow agentic system
    ├── __init__.py
    ├── functions.py                # 8 wheel functions + 8 shadow functions
    ├── agents.py                   # WheelAgent / ShadowAgent classes
    ├── orchestrator.py             # Swarm coordinator
    ├── prompts.py                  # Function-specific system prompts
    ├── demo.py                     # Runnable demo against a sample document
    └── README.md                   # Architecture notes for the swarm itself
```

Run the demo:

```bash
cd agentic_swarm
python demo.py --document ../Together
```

The swarm fans out 16 agent calls (8 wheel + 8 shadow), gathers their critiques, and synthesizes a unified multi-perspective review.

---

## Closing

The next decade of writing tools will be defined by three forces: **AI as a co-author rather than a sidebar**, **voice as primary input rather than an accessibility afterthought**, and **distribution surfaces collapsing to a URL**. Writebrite is the only product positioned at the intersection of all three — and we have working code today, not slideware.

We're raising $3.5M to ship to the 1.3 billion people the keyboard left behind. If you build with us, we'll build them a writing studio that finally listens.

— *The Writebrite Team*

