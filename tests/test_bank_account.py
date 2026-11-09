"""
Unit tests for the BankAccount class.
"""
import unittest
from decimal import Decimal
from test_account_status import AccountStatus
from account.bank_account import BankAccount
from account.client import Client

class test_bank_account(unittest.TestCase):
    """Unit tests for the BankAccount class."""
    def setUp(self):
        self.__account_id = 20019
        self.__balance = Decimal("6700.99")
        self.__owner = Client(1009,"saad Nidae","snidae@rrc.ca")
        self.__status = AccountStatus.ACTIVE

    def test_init_new_instance(self):
        """Test the initialization of a new BankAccount instance."""
        self.setUp()
        self.assertIsInstance(self.__account_id,int)
        self.assertIsInstance(self.__balance,Decimal)
        self.assertIsInstance(self.__owner,Client)
        self.assertIsInstance(self.__status,AccountStatus)

if __name__ == "__main__":
    unittest.main()