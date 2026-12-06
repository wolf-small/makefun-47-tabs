import os
from pathlib import Path

LINE = "47 tabs, 1 typo: 1 for the fix, 44 for the etymology spiral, 1 for the support group, and 1 for the victory lap."


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
