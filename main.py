"""The Funniest One-Line Excuse for Being Late.

Writes one line giving a funny excuse for being late: human, original, [edit-fix]
and straight-faced enough to almost work. [edit-fix]
Gate: /output/entry.txt, UTF-8, 1-120 characters, not only whitespace.
Revised: excuse is one image — the alarm quitting — with no extra setup.
"""

# Edit-fix pass 1: comment-only touch, entry text untouched.
import os

TEXT = "My alarm clock filed for retirement overnight, and HR still hasn't approved the replacement."


# Edit-fix pass 2: second comment-only touch, no code changed.
def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
