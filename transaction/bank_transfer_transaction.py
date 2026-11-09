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
from account.account_status import AccountStatus
from fee.base_percentage_fee_strategy import BasePercentageFeeStrategy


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
        fee_strategy = BasePercentageFeeStrategy(Decimal('1.00'), Decimal('0.07'))
        super().set_fee_strategy(fee_strategy)

    @property
    def target_account(self):
        """Returns the target bank account for the transaction."""
        return self.__target_account

    # @property
    # def fees(self)-> Decimal:
    #     if (self.amount * Decimal('0.07')) <= Decimal('1.00'):
    #         return Decimal('1.00')
    #     else:
    #         return self.amount * Decimal('0.07')
        

    def process(self):
        """Processes the bank transfer transaction, performing necessary checks and updating account balances."""
        if self.__target_account.status != AccountStatus.ACTIVE: # Check if the target account is active
            self.status = TransactionStatus.FAILED
            raise ValueError("target account is not active for bank transfer transaction.")

        if self.account.status != AccountStatus.ACTIVE: # Check if the source account is active
                    self.status = TransactionStatus.FAILED
                    raise ValueError("Source account is not active for bank transfer transaction.")

        if self.account.balance < (self.amount   + super().fees): # Check if the source account has sufficient funds including fees
            self.status = TransactionStatus.FAILED
            raise ValueError("Insufficient funds for bank transfer transaction.")
        
        if self.status == TransactionStatus.PENDING: # Proceed with processing if the transaction is still pending
            self.account.withdraw(self.amount + super().fees)
            self.target_account.deposit(self.amount)
            self.status = TransactionStatus.PROCESSED # Mark the transaction as successfully processed
            self.on_processed.notify(self) # Notify all registered listeners that the transaction has been processed

    def __str__(self):
        return f'ID: {self.transaction_id}\nSTATUS: {self.status.name}\nAMOUNT: ${self.amount:,.2f}\nSOURCE ACCT: {self.account.account_id} --> TARGET ACCT: {self.__target_account.account_id}'