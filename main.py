"""Write the final one-line late-reply excuse to /output/entry.txt."""
from pathlib import Path

ENTRY_TEXT = "Sorry — your message caught me mid-small-task, and that task is now a lifestyle."


def main() -> None:
    output_dir = Path("/output")
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        target = output_dir / "entry.txt"
        target.write_text(ENTRY_TEXT, encoding="utf-8")
    except OSError:
        target = Path(__file__).resolve().parent / "entry.txt"
        target.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
