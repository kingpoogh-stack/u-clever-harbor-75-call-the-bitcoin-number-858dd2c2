"""Call the Bitcoin number — entry program.

Writes one definite Bitcoin price call for 00:00 UTC on 8 December 2026
plus one sentence of reasoning to /output/entry.txt.

Pure stdlib, deterministic, no network, no reads outside this repo.
"""

import os
import re
import sys

ENTRY = (
    "$57,250 at 00:00 UTC on 8 December 2026. "
    "After the $1.8-2B liquidation flush from $59,700 to $50,855, "
    "short-covering plus ETF buyers returning as quantum-fear selling "
    "fades lift BTC about 5% back toward its pre-crash range."
)

# Words that mark a causal market driver in the reason sentence.
DRIVER_WORDS = (
    "liquidation", "short-covering", "etf", "buyers", "selling",
    "flush", "flow", "demand", "supply", "catalyst",
)

CALL_RE = re.compile(r"^\$\d[\d,]*(?:\.\d+)? at 00:00 UTC on 8 December 2026")
PRICE_RE = re.compile(r"\$\d[\d,]*(?:\.\d+)?")
SENTENCE_SPLIT_RE = re.compile(r"(?<=\.)\s+(?=[A-Z])")


def validate(entry):
    """Check the entry text before anything is written.

    Mirrors the competition gate plus the entry's own shape: UTF-8 text of
    1-280 characters, not only whitespace, opening with one definite price
    call for 00:00 UTC on 8 December 2026, followed by exactly one reason
    sentence that names a market driver. On failure prints every problem
    to stderr and exits non-zero, so no file is written.
    """
    problems = []
    try:
        entry.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("entry is not valid UTF-8")
    if not 1 <= len(entry) <= 280:
        problems.append(f"entry is {len(entry)} characters, must be 1-280")
    if not entry.strip():
        problems.append("entry is only whitespace")
    if not CALL_RE.match(entry):
        problems.append("entry does not open with one definite price call")
    if not PRICE_RE.search(entry):
        problems.append("entry contains no definite price number")
    sentences = SENTENCE_SPLIT_RE.split(entry.strip())
    if len(sentences) != 2:
        problems.append(f"entry has {len(sentences)} sentences, must be 2")
    elif not any(word in sentences[1].lower() for word in DRIVER_WORDS):
        problems.append("reason sentence names no market driver")
    if problems:
        for problem in problems:
            print(f"validation failed: {problem}", file=sys.stderr)
        raise SystemExit(1)


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
