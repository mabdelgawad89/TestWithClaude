"""Replace the quote section of README.md with today's quote."""

import datetime
import pathlib
import re

QUOTES = [
    ("The secret of getting ahead is getting started.", "Mark Twain"),
    ("It always seems impossible until it's done.", "Nelson Mandela"),
    ("Simplicity is the ultimate sophistication.", "Leonardo da Vinci"),
    ("Well done is better than well said.", "Benjamin Franklin"),
    ("The best way to predict the future is to invent it.", "Alan Kay"),
    ("Quality is not an act, it is a habit.", "Aristotle"),
    ("Do what you can, with what you have, where you are.", "Theodore Roosevelt"),
    ("Life is really simple, but we insist on making it complicated.", "Confucius"),
    ("Make it work, make it right, make it fast.", "Kent Beck"),
    ("Small steps every day add up to big results.", "Unknown"),
]

README = pathlib.Path(__file__).resolve().parent.parent / "README.md"
PATTERN = re.compile(r"<!-- QUOTE:START -->.*?<!-- QUOTE:END -->", re.DOTALL)


def main() -> None:
    today = datetime.datetime.now(datetime.timezone.utc).date()
    text, author = QUOTES[today.toordinal() % len(QUOTES)]
    block = (
        "<!-- QUOTE:START -->\n"
        f'> "{text}"\n>\n> — {author}\n\n'
        f"_Last updated: {today.isoformat()}_\n"
        "<!-- QUOTE:END -->"
    )
    content = README.read_text(encoding="utf-8")
    if not PATTERN.search(content):
        raise SystemExit("Quote markers not found in README.md")
    README.write_text(PATTERN.sub(block, content), encoding="utf-8")
    print(f"Quote for {today}: {text} — {author}")


if __name__ == "__main__":
    main()
