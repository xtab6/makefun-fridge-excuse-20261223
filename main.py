"""The 2 AM Fridge Excuse — one line, fridge's voice, under 15 words."""

from pathlib import Path

LINE = "I saw who took the snacks at 2 AM, but I plead shelf-incrimination."


def main() -> None:
    output = Path("/output")
    try:
        output.mkdir(parents=True, exist_ok=True)
        probe = output / ".write-probe"
        probe.write_text("ok", encoding="utf-8")
        probe.unlink()
    except OSError:
        output = Path("output")
        output.mkdir(parents=True, exist_ok=True)
    # Clean only the contents of the output folder, never the folder itself.
    for child in output.iterdir():
        if child.is_file():
            child.unlink()
    (output / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
