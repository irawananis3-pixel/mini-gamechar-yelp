import os
from pathlib import Path

ENTRY = (
    "★★☆☆☆: He loots my corpse for a +2 hat, calls it 'build optimization,' "
    "then walks me into the same spike trap eleven times in a row. I respawn. He "
    "calls that teamwork. Would not party again."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
