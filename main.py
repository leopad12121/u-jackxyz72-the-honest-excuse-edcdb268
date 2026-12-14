"""The Honest Excuse — one text to /output/entry.txt. Deterministic."""

import os
from pathlib import Path

TEXT = "I wasn't blocked, I was waiting for the panic to arrive — panic is the only project manager I've ever actually listened to."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()
