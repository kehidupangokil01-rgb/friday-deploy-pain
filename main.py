#!/usr/bin/env python3
"""Print the one-line entry for the Deploying on a Friday bounty."""
import os

ENTRY = (
    "I deployed Friday at 4:47 so the weekend could test in prod; "
    "1,847 users are now QA, none volunteered, and rollback is Monday."
)


def main() -> None:
    # Deliverable: one line, written verbatim to entry.txt.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
