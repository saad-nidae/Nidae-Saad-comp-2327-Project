"""
This module defines the BankAccount class
The BankAccount class has the following attributes:
    account_id: The unique identity of the account.
    balance: The balance of the account.
    owner: The owner of the account.
    status: The status of the account.
The BankAccount class has the following methods:
    deposit: Deposits money into the account.
    withdraw: Withdraws money from the account.
"""
# import the Decimal class from the decimal module, AccountStatus class from the account_status module, and Client class from the client module
from decimal import Decimal
from account.account_status import AccountStatus
from account.client import Client 

# Define the BankAccount class
class BankAccount :

    def __init__(self, account_id: int, balance: Decimal, owner: Client,
                 status: AccountStatus)-> None:
        """ Initialaize a new BankAccount
        Args:
            account-id: The unique identity of the account.
            balance: the balance of the account.
            owner: the owner of the account.
            status: the stats of the account.

            Raises:
            ValueError: if account id is less than or equal to zero.
        """
        if account_id <= 0: # Check if the account id is valid
            raise ValueError("account id must be a Value greater than zero")
        
        # define the private attributes for account_id, balance, owner, and status
        self.__account_id = account_id
        self.__balance = balance
        self.__owner = owner
        self.__status = status

    # Define properties for account_id, balance, owner, and status
    @property
    def account_id(self)-> int:
        """Get the account ID."""
        return self.__account_id

    @ property
    def balance(self)-> Decimal:
        """Get the account balance."""
        return self.__balance
    
    @property
    def owner(self)-> Client:
        """Get the account owner."""
        return self.__owner

    @property
    def status(self)-> AccountStatus:
        """Get the account status."""
        return self.__status
    
    # define a nethod to update the balance of an account
    def __update_balance(self, amount:Decimal)-> None:
        """Update the account balance by the specified amount."""
        self.__balance += amount

    # define methods to deposit and withdraw money from the account
    def deposit(self, amount:Decimal)-> None:
        """Deposit the specified amount into the account."""
        if amount < 0:
            raise ValueError ("amount must be a value equal or greater than zero")
        self.__update_balance(amount)

    def withdraw(self,amount:Decimal)->None:
        """Withdraw the specified amount from the account."""
        if amount < 0:
            raise ValueError ("amount must be a value equal or greater than zero")
        if amount > self.__balance:
            raise ValueError("Amount cannot exceed the account balance")
        self.__update_balance(-amount)

    # Override the __str__ method to provide a string representation of the BankAccount object
    def __str__(self):
        """Return a string representation of the BankAccount object."""
        return f"Account number : {self.__account_id}, Balance : {self.__balance:,.2f},"

