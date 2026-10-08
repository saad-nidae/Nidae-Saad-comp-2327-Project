"""
This module contains the CreditCardTransaction class, which represents a credit card transaction.
The CreditCardTransaction class inherits from the Transaction class.
this class has specific attributes and methods:
    +Authorization_code 'attribute'
    +Fees "calculation method'.
"""

from decimal import Decimal
from transaction import transaction_status
from transaction.transactions import Transaction
from account.bank_account import BankAccount

class CreditCardTransaction(Transaction):
    def __init__(self, transaction_id: str, amount: Decimal, source_account: BankAccount, authorization_code: str):
        super().__init__(transaction_id, amount, source_account)
        self.__authorization_code = authorization_code

    @property
    def authorization_code(self):
        return self.__authorization_code

    @property
    def fees(self)-> Decimal:
        # Logic to calculate credit card transaction fees
        return self.amount * Decimal('0.02')  # Example fee calculation (2% of the amount)
        

    def process(self):
        if self.account.status != "Active":
            self.status = transaction_status.TransactionStatus.FAILED
            raise ValueError("Source account is not active for credit card transaction.")

        if (self.account.balance + self.fees) >= self.amount:
            self.status = transaction_status.TransactionStatus.FAILED
            raise ValueError("Insufficient funds for credit card transaction.")

        if not self.__authorization_code:
            self.status = transaction_status.TransactionStatus.FAILED
            raise ValueError("Authorization code is required for credit card transaction.")
                
        if self.status == transaction_status.TransactionStatus.PENDING:
            self.account.withdraw(self.amount + self.fees)
            self.status = transaction_status.TransactionStatus.PROCESSED

    def __str__(self):
        return f"ID: {self.transaction_id}\n\
        STATUS: {self.status.name}\n\
        AMOUNT: ${self.amount:,.2f}\n\
        SOURCE ACCT: {self.account.account_id}\n\
        AUTH CODE: {self.__authorization_code}"