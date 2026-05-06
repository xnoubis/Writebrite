"""Run the wheel-and-shadow swarm against a document.

Usage:
    python demo.py --document ../Together
    python demo.py --document ../README.md --backend anthropic
    python demo.py --document ../Together --backend stub --json out.json
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

# Allow `python demo.py` from inside the package directory.
PKG_PARENT = Path(__file__).resolve().parent.parent
if str(PKG_PARENT) not in sys.path:
    sys.path.insert(0, str(PKG_PARENT))

from agentic_swarm.clients import AnthropicClient, StubClient
from agentic_swarm.orchestrator import SwarmOrchestrator


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run the Writebrite wheel-and-shadow swarm.")
    parser.add_argument("--document", required=True, help="Path to a text/markdown document to review.")
    parser.add_argument(
        "--backend",
        choices=("auto", "anthropic", "stub"),
        default="auto",
        help="Which LLM backend to use. 'auto' picks anthropic if ANTHROPIC_API_KEY is set, else stub.",
    )
    parser.add_argument("--model", default="claude-opus-4-7", help="Model id for the anthropic backend.")
    parser.add_argument("--serial", action="store_true", help="Run agents serially instead of in parallel.")
    parser.add_argument("--json", help="If provided, write the full report JSON to this path.")
    return parser.parse_args()


def pick_client(args: argparse.Namespace):
    backend = args.backend
    if backend == "auto":
        backend = "anthropic" if os.environ.get("ANTHROPIC_API_KEY") else "stub"
    if backend == "anthropic":
        return AnthropicClient(model=args.model), backend
    return StubClient(), backend


def render_report(report) -> str:
    lines = ["", "=" * 72, "WRITEBRITE WHEEL-AND-SHADOW SWARM REPORT", "=" * 72, ""]

    lines.append("Wheel reviews (conscious functions)")
    lines.append("-" * 72)
    for code, review in report.wheel_reviews.items():
        lines.append(f"  {code:>3} | {review.headline}")
    lines.append("")

    lines.append("Shadow reviews (unconscious counterparts)")
    lines.append("-" * 72)
    for code, review in report.shadow_reviews.items():
        lines.append(f"  {code:>3} | {review.headline}")
    lines.append("")

    synthesis = report.synthesis or {}
    lines.append("Synthesis")
    lines.append("-" * 72)
    headline = synthesis.get("headline", "(no synthesis headline)")
    lines.append(f"  Headline: {headline}")
    for tension in synthesis.get("axis_tensions", []) or []:
        lines.append(f"  [{tension.get('axis', '?')}] {tension.get('tension', '')}")
    lines.append("")
    lines.append("  Top actions:")
    for i, action in enumerate(synthesis.get("top_actions", []) or [], 1):
        verb = action.get("action", "")
        sup = ", ".join(action.get("supporting_functions", []) or [])
        dis = ", ".join(action.get("dissenting_functions", []) or [])
        lines.append(f"    {i}. {verb}")
        if sup:
            lines.append(f"       supporting: {sup}")
        if dis:
            lines.append(f"       dissenting: {dis}")
    lines.append("")
    lines.append("=" * 72)
    return "\n".join(lines)


def main() -> int:
    args = parse_args()
    doc_path = Path(args.document).expanduser().resolve()
    if not doc_path.exists():
        print(f"error: document not found: {doc_path}", file=sys.stderr)
        return 2
    document = doc_path.read_text(encoding="utf-8")

    client, backend = pick_client(args)
    print(f"Running swarm with backend={backend} on {doc_path.name} ({len(document)} chars)...")

    orchestrator = SwarmOrchestrator(client=client, parallel=not args.serial)
    report = orchestrator.run(document)

    print(render_report(report))

    if args.json:
        out = Path(args.json).expanduser().resolve()
        out.write_text(report.to_json(), encoding="utf-8")
        print(f"Wrote full JSON report to {out}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
