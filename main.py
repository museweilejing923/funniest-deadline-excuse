"""Deadline excuse: the deadline showed up like a surprise guest."""
import os, sys
ENTRY = "The deadline arrived early and uninvited, without snacks, so I hid until it left, like any surprise guest."
MAX_LEN = 120
GUEST_WORDS = ("uninvited", "snacks", "hid")
OUT_PATH = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")

def non_empty(line):
    return bool(line.strip())

def within_limit(line):
    return len(line) <= MAX_LEN

def plain_chars(line):
    return "\n" not in line and not any(ord(c) < 32 for c in line)

def ends_period(line):
    return line.endswith(".")

def names_deadline(line):
    return "deadline" in line.lower()

def guest_metaphor(line):
    low = line.lower(); return all(w in low for w in GUEST_WORDS)

def lands_on_guest(line):
    return line.lower().endswith("guest.")
RULES = [("empty", non_empty), ("over_limit", within_limit), ("bad_chars", plain_chars), ("no_period", ends_period), ("no_deadline", names_deadline), ("no_metaphor", guest_metaphor), ("flat_ending", lands_on_guest)]

def check_entry(line):
    for tag, guard in RULES:
        if not guard(line):
            print(f"rejected: {tag}", file=sys.stderr); raise SystemExit(1)

def write_output():
    target_dir = os.path.dirname(OUT_PATH) or "."
    os.makedirs(target_dir, exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as fh: fh.write(ENTRY + "\n")

def verify_output():
    with open(OUT_PATH, "rb") as fh: saved = fh.read()
    if saved != (ENTRY + "\n").encode("utf-8"): print("rejected: saved_differs", file=sys.stderr); raise SystemExit(1)

def main(): check_entry(ENTRY); write_output(); verify_output()
if __name__ == "__main__": main()
