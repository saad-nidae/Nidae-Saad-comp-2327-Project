"""
This module defines the BankCardTransaction class, which represents a bank card transaction between two bank accounts.
It inherits from the Transaction class.
This class includes additional attributes and methods:
    +target_account 'attribute'
    +Fees "calculation method'.
"""
#import necessary modules
from decimal import Decimal
from transaction.transaction_status import TransactionStatus
from transaction.transactions import Transaction
from account.bank_account import BankAccount


class BankTransferTransaction(Transaction):
    """
    Represents a bank card transaction between two bank accounts.
    Inherits from the Transaction class.
    args:
        target_account (BankAccount): The target bank account for the transaction.    
    raises:
        ValueError: 
        If the source or target account is not active
        If there are insufficient funds for the transaction
        If the authorization code is missing.
    """
    def __init__(self, transaction_id: str, amount: Decimal, source_account: BankAccount, target_account: BankAccount):
        super().__init__(transaction_id, amount, TransactionStatus.PENDING,source_account)
        self.__target_account = target_account

    @property
    def target_account(self):
        return self.__target_account

    @property
    def fees(self)-> Decimal:
        if (self.amount * Decimal('0.07')) <= Decimal('1.00'):
            return Decimal('1.00')
        else:
            return self.amount * Decimal('0.07')
        

    def process(self):
        if self.account.status != "Active" or self.__target_account.status != "Active":
            self.status = transaction_status.TransactionStatus.FAILED
            raise ValueError("Source or target account is not active for bank transfer transaction.")

        if (self.account.balance + self.fees) >= self.amount:
            self.status = transaction_status.TransactionStatus.FAILED
            raise ValueError("Insufficient funds for bank transfer transaction.")

        if not self.__authorization_code:
            self.status = transaction_status.TransactionStatus.FAILED
            raise ValueError("Authorization code is required for bank transfer transaction.")
        
        if self.status == transaction_status.TransactionStatus.PENDING:
            self.account.withdraw(self.amount + self.fees)
            self.status = transaction_status.TransactionStatus.PROCESSED

    def __str__(self):
        return f"ID: {self.transaction_id}\n\
        STATUS: {self.status.name}\n\
        AMOUNT: ${self.amount:,.2f}\n\
        SOURCE ACCT: {self.account.account_id} --> TARGET ACCT: {self.__target_account.account_id}"