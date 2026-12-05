"""
This module defines the BankTransferTransaction class.
The class represents a transfer of money between two bank accounts and inherits
from the Transaction class. The fee is $1.00 or 7% of the transaction amount,
whichever is higher.
BankTransferTransaction class attributes:
    target_account: The account that receives the money.
The BankTransferTransaction class has the following methods:
    __init__: Initializes a new bank transfer transaction.
    process: Processes the bank transfer transaction.
    __str__: Returns a string representation of the bank transfer transaction.
"""

__author__ = "Saad Nidae"
__version__ = "1.0.0"

from decimal import Decimal

from account.account_status import AccountStatus
from account.bank_account import BankAccount
from fee.base_percentage_fee_strategy import BasePercentageFeeStrategy
from transaction.transaction_status import TransactionStatus
from transaction.transactions import Transaction


class BankTransferTransaction(Transaction):
    """Represents a transfer of money between two bank accounts."""

    def __init__(self, transaction_id: str, amount: Decimal,
                 source_account: BankAccount, target_account: BankAccount) -> None:
        """Initializes a new instance of the BankTransferTransaction class.

        Args:
            transaction_id: The unique identity of the transaction.
            amount: The amount of the transaction.
            source_account: The account the money is withdrawn from.
            target_account: The account the money is deposited into.

        Raises:
            ValueError: If the transaction id is blank or the amount is less
                than or equal to zero.
        """

        super().__init__(transaction_id, amount, TransactionStatus.PENDING, source_account)
        self.__target_account = target_account
        self.set_fee_strategy(BasePercentageFeeStrategy(Decimal("1.00"), Decimal("0.07")))

    @property
    def target_account(self) -> BankAccount:
        """Returns the account the money is deposited into."""

        return self.__target_account

    def process(self) -> None:
        """Processes the transaction.

        The amount and the fees are withdrawn from the source account, the
        amount is deposited into the target account and the on_processed event
        is raised. Nothing is done if the transaction is not pending.

        Raises:
            ValueError: If the source or the target account is not active, or
                the balance of the source account is less than the amount plus
                the fees.
        """

        if self.__target_account.status != AccountStatus.ACTIVE:
            self.status = TransactionStatus.FAILED
            raise ValueError("target account is not active for bank transfer transaction.")

        if self.account.status != AccountStatus.ACTIVE:
            self.status = TransactionStatus.FAILED
            raise ValueError("Source account is not active for bank transfer transaction.")

        if self.account.balance < (self.amount + self.fees):
            self.status = TransactionStatus.FAILED
            raise ValueError("Insufficient funds for bank transfer transaction.")

        if self.status == TransactionStatus.PENDING:
            self.account.withdraw(self.amount + self.fees)
            self.target_account.deposit(self.amount)
            self.status = TransactionStatus.PROCESSED
            self.on_processed.notify(self)

    def __str__(self) -> str:
        """Returns a string representation of the transaction, including the target account."""

        return f"{super().__str__()} --> TARGET ACCT: {self.__target_account.account_id}"
