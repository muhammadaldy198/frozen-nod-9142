"""Gate checks for the 1% frozen-frame line.

The line is judged on the sealed 1-to-140 character gate. These checks
read the exact text the program writes, confirm the one-line shape, and
confirm the death event stays in the final clause: a frozen frame still
nodding at a question that was never heard, with nothing after it.
"""

import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from main import ENTRY_TEXT

LINE = ENTRY_TEXT


def output_text() -> str:
    subprocess.run(
        [sys.executable, "main.py"],
        cwd=str(Path(__file__).resolve().parent),
        check=True,
        capture_output=True,
        text=True,
    )
    return Path("/output/entry.txt").read_text(encoding="utf-8")


def gate_ok(text: str) -> bool:
    return 1 <= len(text) <= 140 and bool(text.strip()) and "\n" not in text


def test_line_shape() -> None:
    assert gate_ok(LINE)
    assert "1%" in LINE
    assert "mid-video-call" in LINE
    assert "frozen frame" in LINE
    assert "nodding" in LINE
    assert "never heard" in LINE
    assert LINE.endswith("heard.")
    assert "ghost" not in LINE
    assert "driver" not in LINE
    assert "circling" not in LINE


def test_program_output_matches() -> None:
    produced = output_text()
    assert produced == LINE
    assert gate_ok(produced)


if __name__ == "__main__":
    test_line_shape()
    test_program_output_matches()
    print("redo6 gate checks passed;", len(LINE), "chars")
