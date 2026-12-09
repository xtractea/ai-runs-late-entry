#!/usr/bin/env python3
"""Write the AI-runs-late excuse entry to /output/entry.txt and print it."""
import os

LINE = "Sorry I'm late — I found 47 faster routes to work, ranked them by confidence, and still chose the one marked 'probably fine.'"


def main():
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
