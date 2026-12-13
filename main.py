import os

# One Line to Your Boss You'd Never Send: the line you would say to
# your boss if there were no consequences. It names the exact moment —
# the all-hands where your idea came back with the boss's name on it —
# and lands on a turn: spell my name right on the slide.
LINE = "In the all-hands you presented my idea as yours — next time, spell my name right on the slide."

def main():
    # The gate requires 1 to 200 characters, not only whitespace.
    text = LINE.strip()
    assert 1 <= len(text) <= 200, f"line must be 1-200 chars, got {len(text)}"
    out_path = "/output/entry.txt"
    # For local testing, fall back to ./output/entry.txt if /output is not writable
    try:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(text)

if __name__ == "__main__":
    main()
