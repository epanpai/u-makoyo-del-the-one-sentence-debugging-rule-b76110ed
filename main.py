#!/usr/bin/env python3
"""Entry for make.fun: The One-Sentence Debugging Rule.

Writes one debugging rule (172 characters, gate 1-200) to
/output/entry.txt. The trap is a failure masked by retries: a
job or test that passes on its third attempt looks green while
failing two times out of three, and each retry overwrites the
error that would have explained why. The move is to log every
attempt's error before the next try erases it and to count
retries as failures, so the hidden 67% failure rate surfaces
instead of shipping behind a green check.

Deterministic, standard library only, no network, no secrets.
Local check: MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
from pathlib import Path

ENTRY = (
    "A pass on the third retry is not a pass: log every attempt's "
    "error before the next try erases it and count retries as "
    "failures, or the green check hides a 67% failure rate."
)


def validate(entry: str) -> None:
    """Guard the gate locally so a bad edit fails before submission."""
    if not 1 <= len(entry) <= 200:
        raise ValueError(f"entry is {len(entry)} characters, gate is 1-200")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if entry != entry.strip() or "  " in entry:
        raise ValueError("entry must have no stray whitespace")
    if not entry.endswith("."):
        raise ValueError("entry must be one complete sentence")
    if entry.count(".") != 1:
        raise ValueError("entry must be exactly one sentence")
    # The gate reads UTF-8 text; fail locally on anything that
    # would not survive that round trip byte for byte.
    if entry.encode("utf-8").decode("utf-8") != entry:
        raise ValueError("entry must round-trip as UTF-8")
    if len(entry.split()) < 10:
        raise ValueError("entry must be a full rule, not a fragment")


def emit() -> Path:
    validate(ENTRY)
    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    return target


if __name__ == "__main__":
    emit()
