"""Best AI Shorts Formula — Lock Hook, Caption & Retention — make.fun entry.

The program holds one fixed Shorts formula and writes it, byte-exact with
no trailing newline, to /output/entry.txt. It resolves nothing from the
working directory.
"""

import os

PARTS = [
    "HOOK 0-2s: alarm 06:00 + balance moved; ",
    "'My AI farmed while I slept \u2014 what did it do?' ",
    "CAPTIONS: word-by-word bold white, yellow $. ",
    "BEATS 02:00/03:30/05:00, 1 line each; ",
    "0:15 re-hook: failure; 0:25 payoff + next Q. ",
    "TOOLS: CapCut 1080x1920, 1.5s cut. ",
    "SERIES: same alarm/captions/Q",
]
FORMULA = "".join(PARTS)

# The gate allows 1 to 280 characters: refuse loudly instead of writing
# an entry the scorer would reject as invalid.
MAX_CHARS = 280

# The harness sets MAKEFUN_OUTPUT_DIR; default to /output when unset so
# the program also runs unchanged from a plain local checkout.
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    if not 1 <= len(FORMULA) <= MAX_CHARS:
        raise SystemExit(f"entry is {len(FORMULA)} chars, gate allows 1-{MAX_CHARS}")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w",
              encoding="utf-8", newline="") as f:
        f.write(FORMULA)


if __name__ == "__main__":
    main()
