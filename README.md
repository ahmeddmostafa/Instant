# Digital Wallet & Payment System

A desktop application built with **Python** and **Tkinter** that simulates a digital wallet.  
Users can register, log in, deposit, withdraw, and transfer funds — with a full transaction history.

---

## Project Structure

```
digital_wallet/
│
├── main.py         ← Entry point — run this file to start the app
├── models.py       ← All OOP classes (User, Wallet, Transaction, ...)
├── database.py     ← In-memory user storage & authentication
├── gui.py          ← All Tkinter windows and modal dialogs
└── README.md       ← You are here
```

---

## Requirements

| Requirement | Details |
|---|---|
| **Python** | Version 3.8 or higher |
| **External Libraries** | ❌ None — no `pip install` needed |
| **Built-in Libraries Used** | `tkinter`, `abc`, `datetime` |

---

## How to Run

### 1. Make sure all 4 files are in the same folder

```
digital_wallet/
├── main.py
├── models.py
├── database.py
└── gui.py
```

### 2. Open a terminal in that folder and run:

```bash
python main.py
```

### 3. Or in VS Code:
- Open the folder in VS Code
- Open `main.py`
- Press `Ctrl + F5`

---

## Demo Accounts (for testing)

Two accounts are pre-loaded when the app starts:

| Username | PIN  | Balance  |
|----------|------|----------|
| `ahmed`  | 1234 | $1500.00 |
| `sara`   | 5678 | $800.00  |

You can also register a new account from the login screen.

---

## Application Windows

### Login / Register Screen
- Enter your username and PIN to log in
- New users can register directly from this screen
- PIN must be at least 4 characters

### Main Dashboard
- Displays your current balance
- Shows full transaction history in a scrollable table (`ttk.Treeview`)
- Buttons: **Deposit**, **Withdraw**, **Transfer**

### Action Modals (Pop-up Windows)

| Modal | Description |
|---|---|
| **Deposit** | Add funds to your wallet |
| **Withdraw** | Remove funds (blocked if balance is insufficient) |
| **Transfer** | Send funds to another registered user |

---

## OOP Concepts Used

| Concept | Where Applied |
|---|---|
| **Encapsulation** | `balance` and `PIN` are private (`__balance`, `__pin`) |
| **Inheritance** | `CardPayment` and `WalletPayment` inherit from `PaymentMethod` |
| **Polymorphism** | Each payment subclass overrides the `pay()` method differently |
| **Abstraction** | `PaymentMethod` is an abstract class using `ABC` |
| **Composition** | `Wallet` contains a list of `Transaction` objects; `User` contains a `Wallet` and `SecurityManager` |

---

## Class Overview

```
models.py
│
├── Transaction          — stores type, amount, date, details
├── SecurityManager      — stores and validates PIN
├── PaymentMethod (ABC)  — abstract base with pay() method
│   ├── CardPayment      — pays via card number
│   └── WalletPayment    — pays via wallet balance
├── Wallet               — manages balance and transactions
└── User                 — combines Wallet + SecurityManager

database.py
└── Database             — register(), login(), get_user()

gui.py
├── LoginWindow          — login & registration screen
├── DashboardWindow      — main screen with balance & history
├── DepositModal         — pop-up to deposit funds
├── WithdrawModal        — pop-up to withdraw funds
└── TransferModal        — pop-up to transfer to another user
```

---

## Notes

- All data is stored **in memory only** — it resets when you close the app.
- The transfer feature requires the recipient to already have a registered account.
- Invalid amounts (negative or exceeding balance) are blocked with an error message.
