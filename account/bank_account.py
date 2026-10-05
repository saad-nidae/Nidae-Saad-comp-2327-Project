from decimal import Decimal
from account.account_status import AccountStatus
from account.client import Client 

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
        if account_id <= 0:
            raise ValueError("account id must be a Value greater than zero")

        self.__account_id = account_id
        self.__balance = balance
        self.__owner = owner
        self.status = status

    @property
    def account_id(self)-> int:
        return self.__account_id

    @ property
    def balance(self)-> Decimal:
        return self.__balance
    
    @property
    def owner(self)-> Client:
        return self.__owner

    @property
    def status(self)-> AccountStatus:
        return self.__status

    def __update_balance(self, amount:Decimal)-> None:
        self.__balance += amount

    def deposit(self, amount:Decimal)-> None:
        if amount < 0:
            raise ValueError ("amount must be a value equal or greater than zero")
        self.__update_balance(amount)

    def withdraw(self,amount)->None:
        if amount < 0:
            raise ValueError ("amount must be a value equal or greater than zero")
        if amount > self.__balance:
            raise ValueError("Amount cannot exceed the account balance")
        self.__update_balance(-amount)

    def __str__(self):
        return f"Account number : {self.__account_id}, Balance : {self.__balance:,.2f}, "

