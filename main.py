# SPDX-License-Identifier: MIT
import os

LINE = (
    "Great news! Monday's five-minute comma fix is done — it's Thursday, "
    "I maintain a framework now, and the comma has its own migration guide."
)


def main():
    assert 1 <= len(LINE) <= 280 and LINE.strip()
    out = "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
