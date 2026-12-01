"""Ship the bundled one-line pitch to the grader's output folder."""

import os
from pathlib import Path


def main():
    here = Path(__file__).resolve().parent
    payload = (here / "entry.txt").read_bytes()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    with open(target, "wb") as out:
        out.write(payload)
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
