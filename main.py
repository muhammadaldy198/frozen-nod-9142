# SPDX-License-Identifier: MIT
"""Write the dying-phone entry to /output/entry.txt."""

from pathlib import Path

ENTRY_TEXT = "At 1% my phone died mid-video-call, so my boss kept a frozen frame of me nodding at a question I never heard."


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
