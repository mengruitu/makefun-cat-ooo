import os
from pathlib import Path


ENTRY = (
    "My human is on vacation, so please slide anything urgent under the door "
    "and I’ll bat it back unanswered."
)


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
