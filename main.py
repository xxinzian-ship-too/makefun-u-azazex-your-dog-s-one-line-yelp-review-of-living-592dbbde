#!/usr/bin/env python3
"""Dog Yelp-review entry: a single reviewed line.

Validates the review, then writes entry.txt into the output folder
($MAKEFUN_OUTPUT_DIR, default /output). Nothing but the standard
library, and the output never changes between runs.
"""
import os
import sys
from pathlib import Path

REVIEW = "★★★★☆ Great human. Walks punctual, belly rubs elite, cheese policy stingy. Docked one star for vacuuming through my nap and calling the vet 'a surprise adventure.' Would live here again."
REVIEW_CAP = 199
# Scratch-file write plus read-back keeps entry.txt trustworthy.


def review_fault(text):
    """None if the review fits the rules, else what is wrong."""
    if not text or text.strip() == "":
        return "review is missing"
    if "\n" in text or "\r" in text:
        return "review must be one line"
    if len(text) > REVIEW_CAP:
        return f"review length {len(text)} exceeds {REVIEW_CAP}"
    return None


def store_review(text, folder):
    """Write the review to folder/entry.txt, then read it back."""
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    scratch = folder / ".review-scratch"
    written = text + "\n"
    try:
        scratch.write_text(written, encoding="utf-8", newline="\n")
        scratch.chmod(0o644)
        scratch.replace(target)
    except OSError as exc:
        print(f"storing {target} failed: {exc}", file=sys.stderr)
        scratch.unlink(missing_ok=True)
        return 1
    if target.read_text(encoding="utf-8", newline="\n") != written:
        print(f"stored review in {target} looks wrong", file=sys.stderr)
        return 1
    print(f"stored entry.txt ({len(text)} chars)")
    return 0


def go():
    fault = review_fault(REVIEW)
    if fault:
        print(fault, file=sys.stderr)
        return 1
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return store_review(REVIEW, folder)


if __name__ == "__main__":
    raise SystemExit(go())
