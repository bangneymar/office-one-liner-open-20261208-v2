"""The Office One-Liner Open entry.

Writes one joke about office life to /output/entry.txt.
Deterministic: every run writes the exact same bytes.
"""

from pathlib import Path

SETUP = (
    "She argued her point for ten minutes on mute, gesturing like she was "
    "landing a plane, "
)
PUNCH = "and honestly, it was her best presentation all year."

ENTRY_LINE = SETUP + PUNCH


def write_entry(path: Path, line: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(line + "\n", encoding="utf-8")


def main() -> None:
    write_entry(Path("/output") / "entry.txt", ENTRY_LINE)


if __name__ == "__main__":
    main()
