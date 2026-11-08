"""
This module defines the Transaction class, which serves as a parent class for all transaction types.
The class defines some abstract methods which must be implemented by subclasses.
Exemple :
    fess()
    Process()
"""


# import the Decimal class from the decimal module, 
# ABC and abstractmethod from the abc module, 
# TransactionStatus class from the transaction_status module
# BankAccount class from the bank_account module

from decimal import Decimal
from abc import ABC, abstractmethod 
from transaction.transaction_status import TransactionStatus
from account.bank_account import BankAccount

# Parent class for all transaction types
class Transaction(ABC):
    def __init__(self, transaction_id: str, amount:Decimal, status: TransactionStatus.PENDING, account: BankAccount):
        """
        Initialize a new Transaction
        Args:
            transaction_id: The unique identity of the transaction.
            amount: The amount of the transaction.
            status: The status of the transaction
            account: The account associated with the transaction.
        Rises:
            ValueError: if transaction_id is blank or amount is less than or equal to zero.
        """
        # Validate the input parameters
        if not transaction_id:
            raise ValueError("transaction_id cannot be blank")
        if amount <= 0:
            raise ValueError("amount must be greater than zero")
        
        self.__transaction_id = transaction_id
        self.__amount = amount
        self.__status = status
        self.__account = account

    # Define properties for transaction_id, amount, status, and account
    @property
    def transaction_id(self):
        return self.__transaction_id

    @property
    def amount(self):
        return self.__amount

    @property
    def status(self):
        return self.__status

    @property
    def account(self):
        return self.__account

    # Define a setter for the status property
    @status.setter
    def status(self, new_status: TransactionStatus):
        self.__status = new_status

    # Define abstract methods for fees and process
    @property 
    @abstractmethod
    def fees(self)-> Decimal:
        pass

    @abstractmethod
    def process ()-> None:
        pass

    #overriding the __str__ method to provide a string representation of the Transaction object
    def __str__(self):
        return f"ID: {self.transaction_id}\n\
        STATUS: {self.status.name}\n\
        AMOUNT: ${self.amount:,.2f}\n\
        SOURCE ACCT: {self.account.account_id}"
"""
This module defines the Transaction class, which serves as a parent class for all transaction types.
The class defines some abstract methods which must be implemented by subclasses.
Exemple :
    fess()
    Process()
"""


# import the Decimal class from the decimal module, 
# ABC and abstractmethod from the abc module, 
# TransactionStatus class from the transaction_status module
# BankAccount class from the bank_account module

from decimal import Decimal
from abc import ABC, abstractmethod 
from transaction.transaction_status import TransactionStatus
from account.bank_account import BankAccount
from fee.fee_strategy import feeStrategy


# Parent class for all transaction types
class Transaction(ABC):
    def __init__(self, transaction_id: str, amount:Decimal, status: TransactionStatus.PENDING, account: BankAccount):
        """
        Initialize a new Transaction
        Args:
            transaction_id: The unique identity of the transaction.
            amount: The amount of the transaction.
            status: The status of the transaction
            account: The account associated with the transaction.
        Rises:
            ValueError: if transaction_id is blank or amount is less than or equal to zero.
        """
        # Validate the input parameters
        if not transaction_id:
            raise ValueError("transaction_id cannot be blank")
        if amount <= 0:
            raise ValueError("amount must be greater than zero")
        
        self.__transaction_id = transaction_id
        self.__amount = amount
        self.__status = status
        self.__account = account

    # Define properties for transaction_id, amount, status, and account
    @property
    def transaction_id(self):
        return self.__transaction_id

    @property
    def amount(self):
        return self.__amount

    @property
    def status(self):
        return self.__status

    @property
    def account(self):
        return self.__account

    # Define a setter for the status property
    @status.setter
    def status(self, new_status: TransactionStatus):
        self.__status = new_status

    def set_fee_strategy(self, fee_strategy : feeStrategy =None)-> None: # Set the fee strategy for the transaction
        self.__fee_strategy = fee_strategy

    @property 
    def fees(self)-> Decimal:
        return self.__fee_strategy.get_fee(self.amount) if self.__fee_strategy else Decimal('0.00')


    @abstractmethod
    def process ()-> None:
        pass

    #overriding the __str__ method to provide a string representation of the Transaction object
    def __str__(self):
        return f"ID: {self.transaction_id}\n\
        STATUS: {self.status.name}\n\
        AMOUNT: ${self.amount:,.2f}\n\
        SOURCE ACCT: {self.account.account_id}"

