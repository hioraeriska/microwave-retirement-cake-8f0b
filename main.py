"""One polite rule for the shared office microwave.

The sign asks everyone to date their leftovers, then turns the
oldest forgotten dish into a celebrated retiree instead of a
scolding: warm, specific, and ending on the cake.
"""

import os

RULE = (
    "Please date your leftovers, dear friends: Friday's 9-day "
    "lasagne retires as guest of honor, and we've already "
    "bought its cake."
)


def check_rule(text):
    """Gate mirror: UTF-8 text, 1-160 characters, one line."""
    if not 1 <= len(text) <= 160:
        raise ValueError("rule must be 1-160 characters")
    if "\n" in text or not text.strip():
        raise ValueError("rule must be one non-empty line")
    if not text.startswith("Please "):
        raise ValueError("sign must open politely")
    text.encode("utf-8")
    return text


def main():
    line = check_rule(RULE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line)


if __name__ == "__main__":
    main()
