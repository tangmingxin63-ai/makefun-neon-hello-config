"""Funniest one-line excuse for a 400-line config file to print hello world.

Writes the entry line to entry.txt under MAKEFUN_OUTPUT_DIR if set,
otherwise /output (with a local output/ fallback outside the grader).
"""

import os

LINE = "As an agent, I needed a 400-line config file to print 'hello world' — the other 399 lines explain, in production, why the first line was brave enough to say hello."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
