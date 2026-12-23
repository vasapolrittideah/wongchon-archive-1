"""What Shelf has to do."""

import contextlib
import io
import tempfile
import unittest
from pathlib import Path

import shelf

LENT = {"id": 1, "title": "Dune", "loan": {"borrower": "nok", "since": "2026-01-05"}}
FREE = {"id": 2, "title": "Emma"}


class ShelfTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        shelf.STORE = Path(folder.name) / "shelf.json"
        shelf.save([LENT, FREE])

    def shown(self):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            shelf.show()
        return output.getvalue().splitlines()

    def test_a_new_book_gets_the_next_number(self):
        shelf.add("Ulysses")
        self.assertEqual(shelf.load()[-1], {"id": 3, "title": "Ulysses"})

    def test_the_list_says_since_when_a_book_is_out(self):
        self.assertEqual(self.shown()[0], "1. Dune (nok, since 2026-01-05)")

    def test_a_free_book_has_no_note(self):
        self.assertEqual(self.shown()[1], "2. Emma")

    def test_the_list_says_only_who_has_a_book(self):
        self.assertEqual(self.shown()[0], "1. Dune (nok)")

    def test_a_returned_book_is_free(self):
        with contextlib.redirect_stdout(io.StringIO()):
            shelf.give_back(1)
        self.assertNotIn("loan", shelf.load()[0])


if __name__ == "__main__":
    unittest.main()
