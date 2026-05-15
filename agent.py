"""Nosh Tours autonomous agent — daily run.

Steps each run:
  1. pitcher.py   — Gemini generates premium-tone email pitches for any new leads
                    that don't have a pitch yet (skipping do_not_contact list)
  2. outreach.py  — auto-builds outreach.csv and sends APPROVED rows
                    (capped at AGENT['max_pitches_per_day']) with rate limit
  3. replier.py   — checks inbox, classifies replies, auto-sends routine ones,
                    drafts complex ones

Usage:
    python agent.py                  # full daily run
    python agent.py --skip-pitch     # only outreach + replies
    python agent.py --replies-only   # only replier
    python agent.py --dry-run        # don't actually send anything
"""
from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

from config import AGENT

ROOT = Path(__file__).parent


def run(cmd: list[str]) -> int:
    print(f"\n$ {' '.join(cmd)}")
    return subprocess.call(cmd, cwd=str(ROOT))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--skip-pitch", action="store_true")
    ap.add_argument("--replies-only", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--max-pitches", type=int, default=AGENT["max_pitches_per_day"])
    ap.add_argument("--max-replies", type=int, default=AGENT["max_auto_replies_per_day"])
    args = ap.parse_args()

    py = sys.executable

    if not args.replies_only:
        if not args.skip_pitch:
            # Only generate enough new pitches to feed today's send cap (saves Gemini quota).
            run([py, "pitcher.py", "--limit", str(args.max_pitches * 2)])

        # Build outreach.csv from latest pitches
        run([py, "outreach.py", "--build"])

        # Auto-approve up to today's pitch cap (premium B2B, no manual review)
        run([py, "outreach.py", "--auto-approve", "--limit", str(args.max_pitches)])

        outreach_cmd = [py, "outreach.py", "--send", "--limit", str(args.max_pitches)]
        if args.dry_run:
            outreach_cmd.append("--dry-run")
        run(outreach_cmd)

    reply_cmd = [py, "replier.py", "--max", str(args.max_replies)]
    if args.dry_run:
        reply_cmd.append("--dry-run")
    run(reply_cmd)

    print("\n[Nosh Agent] Daily run complete.")


if __name__ == "__main__":
    main()
