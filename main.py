import os
from pathlib import Path

LINE = (
    "You hid me behind the TV, connected 31 devices, let the neighbour's "
    "microwave scream over me \u2014 that blinking red light isn't an error, "
    "it's a divorce filing."
)


def write_entry(output_dir: Path, text: str) -> Path:
    # The router's one-line excuse is the whole entry: write it verbatim,
    # with no trailing newline, so the output stays byte-for-byte stable.
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(text, encoding="utf-8")
    return entry_path


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    write_entry(output_dir, LINE)


if __name__ == "__main__":
    main()
