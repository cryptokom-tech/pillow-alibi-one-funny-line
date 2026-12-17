import os
import sys

LINE = "My alibi? I was under your head the whole time, holding it hostage in the softest hug alive \u2014 ransom: five more minutes."

def main():
    if not (1 <= len(LINE) <= 160):
        print(f"line is {len(LINE)} chars, must be 1-160", file=sys.stderr)
        return 1
    if LINE.strip() == "" or "\n" in LINE:
        print("line must be a single non-blank line", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
