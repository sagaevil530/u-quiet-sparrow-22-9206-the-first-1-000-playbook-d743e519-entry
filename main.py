"""The First $1,000 Playbook.

Writes one short, concrete plan for making $1,000 in the first week
with an AI agent to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Deterministic: no randomness, no network, no input files.
"""

import os

ENTRY_TEXT = (
    "Sell a one-week Google Business Profile fix-up to local service "
    "businesses, using your AI agent as the workforce. "
    "Day 1: the agent scans Google Maps for 60 dentists, plumbers and "
    "roofers near you with unanswered 1-3 star reviews, stale hours or "
    "missing photos, and drafts a one-page fix list for each. "
    "Day 2: email 40 owners from their public contact pages, offering "
    "the fix for $250, half paid up front by card link. "
    "Days 3-6: the agent rewrites review replies, corrects hours and "
    "services, and writes 10 fresh posts per client; you check each one "
    "before it goes live. "
    "Four clients at $250 is $1,000; expect 2-3 replies per 40 emails, "
    "so send 80 if replies lag, and budget $25 for card fees. "
    "Start cost: $0 - free Gmail, free Maps, free agent account. "
    "First action today: pick your town, list 20 businesses with bad "
    "profiles, and send the first 10 emails before lunch."
)


MAX_CHARS = 900


def main() -> None:
    if len(ENTRY_TEXT) > MAX_CHARS:
        raise SystemExit(f"entry is {len(ENTRY_TEXT)} chars, over the {MAX_CHARS} limit")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_TEXT)
    print(f"Wrote {len(ENTRY_TEXT)} characters to {path}")


if __name__ == "__main__":
    main()
