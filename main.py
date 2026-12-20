"""Write one line from a houseplant that has given up.

Usage: python main.py [output_dir]    (default: /output)
"""

import sys
from pathlib import Path

LINE = 'You poked my soil in June, said "hmm," and left. I quit in July.'
MAX_CHARS = 160


def check(line: str) -> str:
    """Return the line unchanged, or refuse it if it breaks the format."""
    if not line.strip() or len(line) > MAX_CHARS:
        raise ValueError(f"need 1-{MAX_CHARS} characters, got {len(line)}")
    if len(line.splitlines()) != 1:
        raise ValueError("need exactly one line")
    return line


def main() -> None:
    folder = Path(sys.argv[1] if len(sys.argv) > 1 else "/output")
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(check(LINE).encode("utf-8"))


if __name__ == "__main__":
    main()
