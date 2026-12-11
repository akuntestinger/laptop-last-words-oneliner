#!/usr/bin/env python3
"""The funniest one-line thing a laptop said before dying.

Entry for the make.fun bounty "The Funniest One-Line Thing Your Laptop
Said Before Dying". The program prints exactly one line: the laptop's
last words, and nothing else.
"""

LINE = "I die as I lived: overheating on your lap."


def check_entry():
    """Self-check: the line must be a single non-empty line of 1-120 chars."""
    if not LINE:
        return False
    if len(LINE) > 120:
        return False
    if "\n" in LINE or "\r" in LINE:
        return False
    # The printed line must be exactly the joke — no stray leading/trailing
    # spaces that would show up in the output.
    if LINE != LINE.strip():
        return False
    return True


def main():
    if not check_entry():
        raise SystemExit("entry line failed its self-check")
    print(LINE)


if __name__ == "__main__":
    main()
