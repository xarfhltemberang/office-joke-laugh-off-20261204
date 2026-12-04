import os
from pathlib import Path


def assemble_line():
    opener = "Our meeting could have been an email,"
    closer = "but the email needed a meeting to decide who should send it."
    return " ".join((opener, closer))


def main():
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    output_file = destination / "entry.txt"
    output_file.write_text(assemble_line() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
