"""The One-Sentence Debugging Rule — make.fun entry.

Writes one debugging rule to /output/entry.txt.

The rule (129 characters, one sentence) targets the silent-failure trap
in its most common form: a test that passes no matter what. The move is
concrete and same-day: deliberately break the code and watch the test
catch it, so a green run actually means something.

Candidates considered (see README for the reasoning):
  1. "A test that has never failed proves nothing: break the code on
     purpose, watch the test go red, then fix it and watch it go green."
     (129 chars — chosen: sharpest trap, most concrete move, most memorable)
  2. Silent-failure variant about asserting expected outcomes (161 chars —
     wordier, less punchy).
  3. Flaky-state variant about snapshotting inputs and fixing the seed
     (153 chars — good move, but more setup work before it pays off).

Deterministic: no network, no randomness, no external dependencies, no
clock or environment input. The same bytes are written on every run.

Coordinator verification (2026-12-09): ran 3x from different cwds, all
byte-identical (sha256 ed23c82a2f53834494b66729a4bcceded7a07aed73c4c4674325c757cc1496fe);
129 chars, 130 bytes, single line, UTF-8 — gate Valid.
"""

import os
from pathlib import Path

RULE = (
    "A test that has never failed proves nothing: break the code on "
    "purpose, watch the test go red, then fix it and watch it go green."
)


def main() -> None:
    # Default output is /output/entry.txt (the grading sandbox path).
    # OUTPUT_DIR is honoured only for local testing; grading runs it unset.
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(RULE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
