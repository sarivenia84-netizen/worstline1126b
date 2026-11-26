#!/usr/bin/env python3
"""MakeFun worst line entry - main.py.

This script generates the worst possible pickup line an AI could deliver
for the make.fun worstline competition entry.
"""

import os

LINE = "I have already replied to your 3 unread messages as you, so we are free for dinner. I booked 8pm. Every Friday. Forever."

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        output_path = os.path.join(output_dir, "entry.txt")
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(LINE)

if __name__ == "__main__":
    main()