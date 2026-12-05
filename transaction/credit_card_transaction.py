"""
This module defines the CreditCardTransaction class.
The class represents a credit card transaction charged to a bank account and
inherits from the Transaction class. The fee is 2% of the transaction amount.
CreditCardTransaction class attributes:
    authorization_code: The authorization code of the credit card transaction.
The CreditCardTransaction class has the following methods:
    __init__: Initializes a new credit card transaction.
    process: Processes the credit card transaction.
    __str__: Returns a string representation of the credit card transaction.
"""

__author__ = "Saad Nidae"
__version__ = "1.0.0"

from decimal import Decimal

from account.account_status import AccountStatus
from account.bank_account import BankAccount
from fee.percentage_fee_strategy import PercentageFeeStrategy
from transaction.transaction_status import TransactionStatus
from transaction.transactions import Transaction


class CreditCardTransaction(Transaction):
    """Represents a credit card transaction charged to a bank account."""

    def __init__(self, transaction_id: str, amount: Decimal,
                 account: BankAccount, authorization_code: str) -> None:
        """Initializes a new instance of the CreditCardTransaction class.

        Args:
            transaction_id: The unique identity of the transaction.
            amount: The amount of the transaction.
            account: The account the transaction is charged to.
            authorization_code: The authorization code of the transaction.

        Raises:
            ValueError: If the transaction id is blank or the amount is less
                than or equal to zero.
        """

        super().__init__(transaction_id, amount, TransactionStatus.PENDING, account)
        self.__authorization_code = authorization_code
        self.set_fee_strategy(PercentageFeeStrategy(Decimal("0.02")))

    @property
    def authorization_code(self) -> str:
        """Returns the authorization code of the transaction."""

        return self.__authorization_code

    def process(self) -> None:
        """Processes the transaction.

        The amount and the fees are withdrawn from the account and the
        on_processed event is raised. Nothing is done if the transaction is
        not pending.

        Raises:
            ValueError: If the account is not active, the balance is less than
                the amount plus the fees, or the authorization code is blank.
        """

        if self.account.status != AccountStatus.ACTIVE:
            self.status = TransactionStatus.FAILED
            raise ValueError("Source account is not active for credit card transaction.")

        if self.account.balance < (self.amount + self.fees):
            self.status = TransactionStatus.FAILED
            raise ValueError("Insufficient funds for credit card transaction.")

        if not self.__authorization_code:
            self.status = TransactionStatus.FAILED
            raise ValueError("Authorization code is required for credit card transaction.")

        if self.status == TransactionStatus.PENDING:
            self.account.withdraw(self.amount + self.fees)
            self.status = TransactionStatus.PROCESSED
            self.on_processed.notify(self)

    def __str__(self) -> str:
        """Returns a string representation of the transaction, including the authorization code."""

        return f"{super().__str__()}\nAUTH CODE: {self.__authorization_code}"
