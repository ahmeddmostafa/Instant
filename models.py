from abc import ABC, abstractmethod
from datetime import datetime

#Transaction 
class Transaction:
    def __init__(self, trans_type: str, amount: float,
                 details: str = "", balance_after: float = 0.0):
        self.__type          = trans_type
        self.__amount        = amount
        self.__details       = details
        self.__balance_after = balance_after
        self.__date          = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
 
    # ── Getters ──
    def get_type(self)          -> str:   return self.__type
    def get_amount(self)        -> float: return self.__amount
    def get_details(self)       -> str:   return self.__details
    def get_balance_after(self) -> float: return self.__balance_after
    def get_date(self)          -> str:   return self.__date
 
    def __str__(self):
        return (f"[{self.__date}] {self.__type.upper()} | "
                f"${self.__amount:.2f} | {self.__details} | "
                f"Balance After: ${self.__balance_after:.2f}")
    
#  SECURITY MANAGER
class SecurityManager:
    def __init__(self, pin: str):
        self.__pin = pin
 
    def check_pin(self, pin: str) -> bool:
        return self.__pin == pin
 
    def change_pin(self, old_pin: str, new_pin: str) -> bool:
        if self.check_pin(old_pin):
            self.__pin = new_pin
            return True
        return False
    
# Payment Method (Abstract)
class PaymentMethod(ABC):
    @abstractmethod
    def pay(self, amount: float) -> str:
        pass
 
 
class CardPayment(PaymentMethod):
    def __init__(self, card_number: str):
        self.__card_number = card_number
 
    def pay(self, amount: float) -> str:
        masked = "**** **** **** " + self.__card_number[-4:]
        return f"Card payment of ${amount:.2f} processed via {masked}"
 
 
class WalletPayment(PaymentMethod):
    def __init__(self, wallet):
        self.__wallet = wallet
 
    def pay(self, amount: float) -> str:
        if self.__wallet.withdraw(amount):
            return f"Wallet payment of ${amount:.2f} completed."
        return "Wallet payment failed: insufficient balance."
    
# Wallet
class Wallet:
    def __init__(self, initial_balance: float = 0.0):
        self.__balance      = initial_balance
        self.__transactions = []
 
    # ── Getters ──
    def get_balance(self) -> float:
        return self.__balance
 
    def get_transactions(self) -> list:
        return list(self.__transactions)
 
    # ── Operations ──
    def deposit(self, amount: float, details: str = "") -> bool:
        if amount <= 0:
            return False
        self.__balance += amount
        desc = details if details else f"Cash deposit of ${amount:,.2f} added to wallet"
        self.__transactions.append(
            Transaction("deposit", amount, desc, self.__balance)
        )
        return True
 
    def withdraw(self, amount: float, details: str = "") -> bool:
        if amount <= 0 or amount > self.__balance:
            return False
        self.__balance -= amount
        desc = details if details else f"Cash withdrawal of ${amount:,.2f} from wallet"
        self.__transactions.append(
            Transaction("withdraw", amount, desc, self.__balance)
        )
        return True
 
    def transfer(self, amount: float, target_wallet,
                 sender_username: str, target_username: str) -> bool:
        if amount <= 0 or amount > self.__balance:
            return False
 
        # Deduct from sender
        self.__balance -= amount
        self.__transactions.append(Transaction(
            "transfer",
            amount,
            f"Sent ${amount:,.2f} to {target_username}",
            self.__balance
        ))
 
        # Add to receiver directly (bypass deposit to set custom details)
        target_wallet._Wallet__balance += amount
        target_wallet._Wallet__transactions.append(Transaction(
            "received",
            amount,
            f"Received ${amount:,.2f} from {sender_username}",
            target_wallet._Wallet__balance
        ))
        return True
    
# user
class User:
    def __init__(self, username: str, pin: str, initial_balance: float = 0.0):
        self.username   = username
        self.__security = SecurityManager(pin)
        self.wallet     = Wallet(initial_balance)
 
    def verify_pin(self, pin: str) -> bool:
        return self.__security.check_pin(pin)
 
    def change_pin(self, old_pin: str, new_pin: str) -> bool:
        return self.__security.change_pin(old_pin, new_pin)
 
    def __str__(self):
        return f"User({self.username}, Balance: ${self.wallet.get_balance():.2f})"