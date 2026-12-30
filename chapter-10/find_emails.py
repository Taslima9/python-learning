import re
import sys
from pathlib import Path

INPUT_FILE = Path("users.txt")
OUTPUT_FILE = Path("emails.txt")
EMAIL_PATTERN = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")


def find_emails(text):
    """Return every email-looking string in text, in the order found."""
    return EMAIL_PATTERN.findall(text)


def main():
    try:
        text = INPUT_FILE.read_text(encoding="utf-8")
    except FileNotFoundError:
        print(f"Error: {INPUT_FILE} not found.", file=sys.stderr)
        return 1
    except (OSError, UnicodeDecodeError) as exc:
        print(f"Error: could not read {INPUT_FILE}: {exc}", file=sys.stderr)
        return 1

    emails = find_emails(text)

    output = "\n".join(emails)
    if emails:
        output += "\n"

    try:
        OUTPUT_FILE.write_text(output, encoding="utf-8")
    except OSError as exc:
        print(f"Error: could not write {OUTPUT_FILE}: {exc}", file=sys.stderr)
        return 1

    for email in emails:
        print(email)

    print(f"Saved {len(emails)} email(s) to {OUTPUT_FILE}.", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
