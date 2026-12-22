"""Prints how many books are out, and for how long. Mali runs it on the first of each month."""

import json
from datetime import date
from pathlib import Path

STORE = Path(__file__).with_name("shelf.json")


def main():
    loans = [book["loan"] for book in json.loads(STORE.read_text()) if "loan" in book]
    print(f"{len(loans)} books are out.")
    for loan in sorted(loans, key=lambda loan: loan["since"]):
        days = (date.today() - date.fromisoformat(loan["since"])).days
        print(f'{loan["borrower"]}: {days} days')


if __name__ == "__main__":
    main()
