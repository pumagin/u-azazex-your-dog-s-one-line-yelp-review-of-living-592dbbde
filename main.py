import os
from pathlib import Path

LINE = (
    "★★★☆☆ He sobbed at a film about a loyal dog, then forgot my dinner "
    "until the credits. Still, on thunder nights he sleeps on the kitchen "
    "floor with me. Terrible management, excellent human."
)


def output_dir() -> Path:
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not raw:
        return Path(__file__).resolve().parent / "out"
    path = Path(raw)
    if path.is_absolute():
        return path
    return Path(__file__).resolve().parent / path


def main() -> None:
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
