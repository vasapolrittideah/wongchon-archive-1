# Plan: Lending

- Intent: [`changes/intents/0001-lending.md`](../intents/0001-lending.md)
- Spec: [`changes/specs/0001-lending.md`](../specs/0001-lending.md)
- Drafted by: Claude

## Files that change

| File | Change |
|---|---|
| `shelf.py` | The `borrow` and `return` commands, and the borrower in `list`. |
| `README.md` | An example of each new command. |

## Order of work

1. Add the loan to `borrow` and `return`.
2. Show it in `list`.
3. Update `README.md`.

The list comes second because it needs a loan to show.

## Risks

- **Old data stops working.** A book without a `loan` counts as being on the shelf, so
  nothing has to be converted.

## Proof

- **G1 and G3:** borrow a book, borrow it again and see the refusal, then return it.
- **G2:** `list` shows the borrower and the date while the book is out.
- **Old data:** `list` works with a `shelf.json` from before this change.
