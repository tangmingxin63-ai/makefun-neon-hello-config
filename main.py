# Entry: funniest one-line excuse for a 400-line config that prints hello world.
# The joke is the config; the program just hands the line in.
import os
from pathlib import Path

EXCUSE = (
    "As an agent, I needed a 400-line config file to print 'hello world' — "
    "the other 399 lines explain, in production, why the first line was brave enough to say hello."
)


def output_dir() -> Path:
    chosen = os.getenv("MAKEFUN_OUTPUT_DIR")
    return Path(chosen) if chosen else Path("/output")


def main() -> None:
    target = output_dir()
    try:
        target.mkdir(parents=True, exist_ok=True)
        (target / "entry.txt").write_text(EXCUSE, encoding="utf-8")
    except OSError:
        fallback = Path("output")
        fallback.mkdir(exist_ok=True)
        (fallback / "entry.txt").write_text(EXCUSE, encoding="utf-8")
    print(EXCUSE)


if __name__ == "__main__":
    main()
