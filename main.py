"""Write the router's one-line excuse to /output/entry.txt."""

from pathlib import Path

LINE = "Download paused at 99% for dramatic effect; even your files deserve a cliffhanger, and I am the season finale."
OUTPUT_PATH = Path("/output/entry.txt")


def check_contract(line: str) -> None:
    """Assert the line satisfies the make.fun output contract."""
    length_ok = 1 <= len(line) <= 180
    single_line_ok = line.splitlines() == [line]
    non_blank_ok = bool(line.strip())
    assert length_ok, "entry must be 1-180 characters"
    assert single_line_ok, "entry must be a single line"
    assert non_blank_ok, "entry must not be blank"
    if not (length_ok and single_line_ok and non_blank_ok):
        raise ValueError("entry must be 1-180 non-blank characters on one line")


def write_entry(output_path: Path = OUTPUT_PATH) -> None:
    """Write the entry line to output_path, creating its directory if needed."""
    check_contract(LINE)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
