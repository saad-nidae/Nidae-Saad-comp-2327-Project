# Automated Bank Transactions Project

A bank client services app built with Python and PySide6 for COMP-2327. A teller can look up a client, view their accounts, and process deposits and withdrawals.

[![Ask DeepWiki](https://deepwiki.com/badge.svg)](https://deepwiki.com/saad-nidae/Nidae-Saad-comp-2327-Project)

**Author:** Saad Nidae / 0420161

## Features

- Search for a client by client number
- View the client's name, email and accounts (balance and status)
- Double-click an active account to deposit or withdraw
- Menu: clear the screen, view the About dialog, exit

## Requirements

- `PySide6`
- `email-validator`

```
pip install PySide6 email-validator
```

## Run

```
python3 main.py
```

Sample client numbers to try: `1001`, `1002`, `1003`, `1004`.

## Run the Tests

```
python3 -m unittest discover -s tests -t .
```

## Project Structure

| Folder | Purpose |
|---|---|
| `account/` | Client, bank account and account status classes |
| `transaction/` | Credit card and bank transfer transactions |
| `fee/` | Fee rules (Strategy pattern) |
| `events/` | Transaction events and listeners (Observer pattern) |
| `ui/` | Windows and dialogs for the GUI |
| `tests/` | Unit tests |

`main.py` starts the application and `design_patterns.py` demonstrates the Strategy and Observer patterns.
