"""Shelf: a command-line tool for a small shared library."""

import argparse
import getpass
import json
import sys
from datetime import date
from pathlib import Path

STORE = Path(__file__).with_name("shelf.json")


def load():
    return json.loads(STORE.read_text()) if STORE.exists() else []


def save(books):
    STORE.write_text(json.dumps(books, indent=2))


def add(title):
    books = load()
    books.append({"id": len(books) + 1, "title": title})
    save(books)


def find(books, number):
    for book in books:
        if book["id"] == number:
            return book
    sys.exit(f"There is no book {number}.")


def borrow(number):
    books = load()
    book = find(books, number)
    if "loan" in book:
        sys.exit(f'{book["loan"]["borrower"]} has "{book["title"]}".')
    book["loan"] = {"borrower": getpass.getuser(), "since": date.today().isoformat()}
    save(books)
    print(f'You have "{book["title"]}".')


def give_back(number):
    books = load()
    book = find(books, number)
    if book.pop("loan", None) is None:
        sys.exit(f'"{book["title"]}" is on the shelf.')
    save(books)
    print(f'"{book["title"]}" is back on the shelf.')


def show():
    for book in load():
        loan = book.get("loan")
        note = f' ({loan["borrower"]}, since {loan["since"]})' if loan else ""
        print(f'{book["id"]}. {book["title"]}{note}')


def main():
    parser = argparse.ArgumentParser(prog="shelf")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("add").add_argument("title")
    commands.add_parser("list")
    commands.add_parser("borrow").add_argument("id", type=int)
    commands.add_parser("return").add_argument("id", type=int)
    arguments = parser.parse_args()
    if arguments.command == "add":
        add(arguments.title)
    elif arguments.command == "borrow":
        borrow(arguments.id)
    elif arguments.command == "return":
        give_back(arguments.id)
    else:
        show()


if __name__ == "__main__":
    main()
