# Entry: One single-sentence error message for an everyday human problem, for the make.fun bounty.
# Verified locally: writes the winning message, 74 characters, 12 words, gate 1-180.
# The message is 1-180 characters, one sentence, at most 25 words.
import os

MESSAGE = "Error 410: The umbrella remains safely at home while heavy rain commences."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(MESSAGE)

if __name__ == "__main__":
    main()
