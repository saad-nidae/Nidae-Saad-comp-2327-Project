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
    """
    Represents a credit card transaction.
    Inherits from the Transaction class.
    args:
        authorization_code (str): The authorization code for the credit card transaction.
    raises:
        ValueError: 
        If the source account is not active
        If there are insufficient funds for the transaction
        If the authorization code is missing.
    """
    def __init__(self, transaction_id: str, amount: Decimal, account: BankAccount, authorization_code: str):
        super().__init__(transaction_id, amount, TransactionStatus.PENDING, account)
        self.__authorization_code = authorization_code
        fee_strategy = PercentageFeeStrategy(Decimal('0.02'))
        super().set_fee_strategy(fee_strategy)
        
    @property
    def authorization_code(self):
        """Returns the authorization code for the credit card transaction."""
        return self.__authorization_code

    # @property
    # def fees(self)-> Decimal:
    #     # Logic to calculate credit card transaction fees
    #     return self.amount * Decimal('0.02')  # Example fee calculation (2% of the amount)
        

    def process(self):
        """Processes the credit card transaction, performing necessary checks and updating account balance."""
        if self.account.status != AccountStatus.ACTIVE: # Check if the source account is active
            self.status = TransactionStatus.FAILED
            raise ValueError("Source account is not active for credit card transaction.")

        if self.account.balance < (self.amount + super().fees): # Check if the source account has sufficient funds including fees
            self.status = TransactionStatus.FAILED
            raise ValueError("Insufficient funds for credit card transaction.")

        if not self.__authorization_code: # Check if the authorization code is provided
            self.status = TransactionStatus.FAILED
            raise ValueError("Authorization code is required for credit card transaction.")
                
        if self.status == TransactionStatus.PENDING: # Proceed with processing if the transaction is still pending
            self.account.withdraw(self.amount + super().fees)
            self.status = TransactionStatus.PROCESSED #  set the transaction status to processed
            self.on_processed.notify(self) # notify all registered listeners that the transaction has been processed

    def __str__(self):
        """Returns a string representation of the credit card transaction, including the authorization code."""
        return f"{super().__str__()}\nAUTH CODE: {self.__authorization_code}"