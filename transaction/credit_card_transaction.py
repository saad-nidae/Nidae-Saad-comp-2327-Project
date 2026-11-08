"""
This module contains the CreditCardTransaction class, which represents a credit card transaction.
The CreditCardTransaction class inherits from the Transaction class.
this class has specific attributes and methods:
    +Authorization_code 'attribute'
    +Fees "calculation method'.
"""

from decimal import Decimal
from transaction.transaction_status import TransactionStatus
from account.account_status import AccountStatus
from transaction.transactions import Transaction
from account.bank_account import BankAccount
from fee.percentage_fee_strategy import PercentageFeeStrategy

class CreditCardTransaction(Transaction):
    def __init__(self, transaction_id: str, amount: Decimal, account: BankAccount, authorization_code: str):
        super().__init__(transaction_id, amount, TransactionStatus.PENDING, account)
        self.__authorization_code = authorization_code
        fee_strategy = PercentageFeeStrategy(Decimal('0.02'))
        super().set_fee_strategy(fee_strategy)
        
    @property
    def authorization_code(self):
        return self.__authorization_code

    # @property
    # def fees(self)-> Decimal:
    #     # Logic to calculate credit card transaction fees
    #     return self.amount * Decimal('0.02')  # Example fee calculation (2% of the amount)
        

    def process(self):
        if self.account.status != AccountStatus.ACTIVE:
            self.status = TransactionStatus.FAILED
            raise ValueError("Source account is not active for credit card transaction.")

        if self.account.balance < (self.amount + super().fees):
            self.status = TransactionStatus.FAILED
            raise ValueError("Insufficient funds for credit card transaction.")

        if not self.__authorization_code:
            self.status = TransactionStatus.FAILED
            raise ValueError("Authorization code is required for credit card transaction.")
                
        if self.status == TransactionStatus.PENDING:
            self.account.withdraw(self.amount + super().fees)
            self.status = TransactionStatus.PROCESSED

    def __str__(self):
        return f'ID: {self.transaction_id}\nSTATUS: {self.status.name}\nAMOUNT: ${self.amount:,.2f}\nSOURCE ACCT: {self.account.account_id}\nAUTH CODE: {self.__authorization_code}'
    