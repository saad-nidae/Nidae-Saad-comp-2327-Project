"""
This module defines the BankAccount class.
The class represents a bank account that holds a balance for a client.
BankAccount class attributes:
    account_id: The unique identity of the account.
    balance: The balance of the account.
    owner: The client who owns the account.
    status: The status of the account.
The BankAccount class has the following methods:
    __init__: Initializes a new bank account.
    deposit: Deposits money into the account.
    withdraw: Withdraws money from the account.
    __str__: Returns a string representation of the bank account.
"""

__author__ = "Saad Nidae"
__version__ = "1.0.0"

from decimal import Decimal
from account.account_status import AccountStatus
from account.client import Client


class BankAccount:
    """Represents a bank account owned by a client."""

    def __init__(self, account_id: int, balance: Decimal, owner: Client,
                 status: AccountStatus) -> None:
        """Initializes a new instance of the BankAccount class.

        Args:
            account_id: The unique identity of the account.
            balance: The balance of the account.
            owner: The client who owns the account.
            status: The status of the account.

        Raises:
            ValueError: If the account id is not greater than zero.
        """

        if account_id <= 0:
            raise ValueError("account id must be a Value greater than zero")

        self.__account_id = account_id
        self.__balance = balance
        self.__owner = owner
        self.__status = status

    @property
    def account_id(self) -> int:
        """Returns the unique identity of the account."""

        return self.__account_id

    @property
    def balance(self) -> Decimal:
        """Returns the balance of the account."""

        return self.__balance

    @property
    def owner(self) -> Client:
        """Returns the client who owns the account."""

        return self.__owner

    @property
    def status(self) -> AccountStatus:
        """Returns the status of the account."""

        return self.__status

    def __update_balance(self, amount: Decimal) -> None:
        """Updates the balance of the account.

        Args:
            amount: The amount to add to the balance. A negative amount
                reduces the balance.
        """

        self.__balance += amount

    def deposit(self, amount: Decimal) -> None:
        """Deposits money into the account.

        Args:
            amount: The amount to deposit.

        Raises:
            ValueError: If the amount is less than zero.
        """

        if amount < 0:
            raise ValueError("amount must be a value equal or greater than zero")

        self.__update_balance(amount)

    def withdraw(self, amount: Decimal) -> None:
        """Withdraws money from the account.

        Args:
            amount: The amount to withdraw.

        Raises:
            ValueError: If the amount is less than zero or greater than the
                balance of the account.
        """

        if amount < 0:
            raise ValueError("amount must be a value equal or greater than zero")

        if amount > self.__balance:
            raise ValueError("Amount cannot exceed the account balance")

        self.__update_balance(-amount)

    def __str__(self) -> str:
        """Returns a string representation of the bank account."""

        return f"Account number : {self.__account_id}, Balance : {self.__balance:,.2f},"
