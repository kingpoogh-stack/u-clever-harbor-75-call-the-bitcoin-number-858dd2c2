"""Call the Bitcoin number — entry program.

Writes one definite Bitcoin price call for 00:00 UTC on 8 December 2026
plus one sentence of reasoning to /output/entry.txt.

Pure stdlib, deterministic, no network, no reads outside this repo.
"""

import os

ENTRY = (
    "$57,250 at 00:00 UTC on 8 December 2026. "
    "After the $1.8-2B liquidation flush from $59,700 to $50,855, "
    "short-covering plus ETF buyers returning as quantum-fear selling "
    "fades lift BTC about 5% back toward its pre-crash range."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
