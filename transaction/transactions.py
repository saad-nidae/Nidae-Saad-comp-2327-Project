"""
This module defines the Transaction abstract class, the parent of all transaction types.
Transaction class attributes:
    transaction_id: The unique identity of the transaction.
    amount: The amount of the transaction.
    status: The status of the transaction.
    account: The account the transaction is processed on.
    on_processed: The event raised when the transaction is processed.
    fees: The fees charged for the transaction.
The Transaction class has the following methods:
    __init__: Initializes a new transaction.
    set_fee_strategy: Sets the strategy used to calculate the fees.
    process: Processes the transaction. Must be implemented by subclasses.
    __str__: Returns a string representation of the transaction.
"""

__author__ = "Saad Nidae"
__version__ = "1.0.0"

from abc import ABC, abstractmethod
from decimal import Decimal

from account.bank_account import BankAccount
from events.event import Event
from fee.fee_strategy import FeeStrategy
from transaction.transaction_status import TransactionStatus


class Transaction(ABC):
    """Represents a transaction. The parent class of all transaction types."""

    def __init__(self, transaction_id: str, amount: Decimal,
                 status: TransactionStatus, account: BankAccount) -> None:
        """Initializes a new instance of the Transaction class.

        Args:
            transaction_id: The unique identity of the transaction.
            amount: The amount of the transaction.
            status: The status of the transaction.
            account: The account the transaction is processed on.

        Raises:
            ValueError: If the transaction id is blank or the amount is less
                than or equal to zero.
        """

        if not transaction_id:
            raise ValueError("transaction_id cannot be blank")

        if amount <= 0:
            raise ValueError("amount must be greater than zero")

        self.__transaction_id = transaction_id
        self.__amount = amount
        self.__status = status
        self.__account = account
        self.__processed_event = Event()
        self.__fee_strategy = None

    @property
    def transaction_id(self) -> str:
        """Returns the unique identity of the transaction."""

        return self.__transaction_id

    @property
    def amount(self) -> Decimal:
        """Returns the amount of the transaction."""

        return self.__amount

    @property
    def status(self) -> TransactionStatus:
        """Returns the status of the transaction."""

        return self.__status

    @status.setter
    def status(self, new_status: TransactionStatus) -> None:
        """Sets the status of the transaction.

        Args:
            new_status: The new status of the transaction.
        """

        self.__status = new_status

    @property
    def account(self) -> BankAccount:
        """Returns the account the transaction is processed on."""

        return self.__account

    @property
    def on_processed(self) -> Event:
        """Returns the event raised when the transaction is processed."""

        return self.__processed_event

    @property
    def fees(self) -> Decimal:
        """Returns the fees charged for the transaction.

        The fees are calculated by the fee strategy. They are zero if no fee
        strategy was set.
        """

        if self.__fee_strategy:
            return self.__fee_strategy.get_fee(self.amount)

        return Decimal("0.00")

    def set_fee_strategy(self, fee_strategy: FeeStrategy = None) -> None:
        """Sets the strategy used to calculate the fees of the transaction.

        Args:
            fee_strategy: The fee strategy to use. If it is None, no fees are charged.
        """

        self.__fee_strategy = fee_strategy

    @abstractmethod
    def process(self) -> None:
        """Processes the transaction. Must be implemented by subclasses."""

        pass

    def __str__(self) -> str:
        """Returns a string representation of the transaction."""

        return (f"ID: {self.transaction_id}\n"
                f"STATUS: {self.status.name}\n"
                f"AMOUNT: ${self.amount:,.2f}\n"
                f"SOURCE ACCT: {self.account.account_id}")
