"""Why this excuse lands: the alarm clock quits its job overnight.
It files for retirement like a tired office worker, not like a gadget.
Then HR has to approve a replacement, so the delay sounds official.
The joke stays deadpan: nobody laughs, nobody apologises, it just is.
That straight face is what makes a late excuse almost believable.
Gate: /output/entry.txt, UTF-8, 1-120 characters, not only whitespace.
"""

# Edit-fix pass 1: comment-only touch, entry text untouched.
import os

TEXT = "My alarm clock filed for retirement overnight, and HR still hasn't approved the replacement."


def get_text() -> str:
    """Return the one-line excuse exactly as written."""
    return TEXT


def check_length(text: str) -> None:
    """Fail fast if the excuse ever grows past the 120-character gate."""
    if len(text) > 120:
        raise ValueError("excuse is over 120 characters")


# Output goes to /output/entry.txt, the gate scorer's fixed path.
# Write the text exactly, with no trailing newline added.
# print() adds a newline on screen only; the file stays newline-free.
def main() -> None:
    text = get_text()
    check_length(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
