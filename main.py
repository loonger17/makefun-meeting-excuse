import os
from pathlib import Path


# The short punchline works because it turns the meeting minutes into the reason to skip the meeting.
def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    entry = "I missed the meeting. After reading the minutes, I can confirm I'd have made it longer."
    if not entry or "\n" in entry or "\r" in entry:
        raise ValueError("Entry must be a nonempty single line.")
    if len(entry) > 150:
        raise ValueError("Entry must be one nonempty line of at most 150 characters.")

    output_dir.mkdir(parents=True, exist_ok=True)
    with (output_dir / "entry.txt").open("w", encoding="utf-8", newline="\n") as file:
        file.write(entry + "\n")


if __name__ == "__main__":
    main()
