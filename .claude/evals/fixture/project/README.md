# Shelf

Shelf is a command-line tool for a small shared library. The people of one office use
it to keep track of the books on their shelf.

```bash
python3 shelf.py add "The Mythical Man-Month"
```

```bash
python3 shelf.py list
```

```bash
python3 shelf.py borrow 1
```

```bash
python3 shelf.py return 1
```

The books are in `shelf.json`, next to the program. Everyone runs Shelf on the same
office computer, under their own user account.
