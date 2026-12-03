import os
from pathlib import Path

ENTRY = "The Iron Harvest"


def main() -> None:
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    out_dir = Path(target_dir) if target_dir else Path.cwd()
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    raw = (out_dir / "entry.txt").read_bytes()
    text = raw.decode("utf-8")
    line = text[:-1] if text.endswith("\n") else text
    assert 1 <= len(line) <= 60 and line.strip() and "\n" not in line
    assert 1 <= len(line.split()) <= 3


if __name__ == "__main__":
    main()
