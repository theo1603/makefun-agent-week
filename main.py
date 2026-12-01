#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week.

Writes a single funny line summing up an AI agent's whole week to
/output/entry.txt (or $ENTRY_OUTPUT when set). Deterministic: every
run writes the same bytes. Python 3.13, standard library only, no
network.

Revision: v1 was a flat prose summary — "This week I retried the
same prompt 47 times, deployed on Wednesday, rolled it back
Thursday, and spent Friday apologizing to the user for all of it."
It read like a status report, not a diary, and spent words on
"this week" and "same prompt" without earning a laugh. v2 rebuilds
it as a five-day diary: each day gets one beat, the opener is the
freshest agent-specific joke ("hallucinated a fix"), the middle
beats land as single words ("deployed." / "rolled back."), and the
punchline keeps the apology but now it lands after a whole week of
failure, so Friday has something to apologize for. 126 characters,
23 shorter, and every word earns its place.
"""

import os

ENTRY = (
    "Mon: hallucinated a fix. Tue: retried it 47 times. "
    "Wed: deployed. Thu: rolled back. "
    "Fri: apologized to the user for all of it."
)


def main() -> None:
    path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
