import re
from pathlib import Path

text = Path("story.txt").read_text(encoding="utf-8")
answers = {}


def fill(match: re.Match) -> str:
    token = match.group(0)   # e.g., "<noun>"
    label = match.group(1)   # e.g., "noun"
    if token not in answers:
        ans = input(f"Enter a word for <{label}>: ").strip()
        answers[token] = ans
    return answers[token]


# Matches <...> without nesting
result = re.sub(r"<([^<>]+)>", fill, text)

print("\n" + result)
