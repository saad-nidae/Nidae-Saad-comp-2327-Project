"""
This module defines the unit tests for the BankAccount class.
This module includes the following tests:
    __init__ Method
        Account id is zero.
        Account id is less than zero.
        Initialize new instance.
    Deposit Method
        Amount is less than zero.
        Amount is added to the balance.
    Withdraw Method
        Amount is less than zero.
        Amount is greater than the balance.
        Amount is subtracted from the balance.
"""

__author__ = "Saad Nidae"
__version__ = "1.0.0"

import unittest
from decimal import Decimal

from account.account_status import AccountStatus
from account.bank_account import BankAccount
from account.client import Client


class TestBankAccount(unittest.TestCase):
    """Unit tests for the BankAccount class."""

    def setUp(self):
        """Sets up the account used by the tests."""

        self.account_id = 20019
        self.balance = Decimal("6700.99")
        self.owner = Client(1009, "Saad Nidae", "snidae@rrc.ca")
        self.status = AccountStatus.ACTIVE
        self.account = BankAccount(self.account_id, self.balance, self.owner, self.status)

    def test_account_id_is_zero(self):
        """Tests that an account id of zero raises a ValueError."""

        with self.assertRaises(ValueError):
            BankAccount(0, self.balance, self.owner, self.status)

    def test_account_id_is_less_than_zero(self):
        """Tests that a negative account id raises a ValueError."""

        with self.assertRaises(ValueError):
            BankAccount(-1, self.balance, self.owner, self.status)

    def test_init_new_instance(self):
        """Tests that a new instance is initialized with the values given."""

        self.assertEqual(self.account_id, self.account.account_id)
        self.assertEqual(self.balance, self.account.balance)
        self.assertIs(self.owner, self.account.owner)
        self.assertEqual(self.status, self.account.status)

    def test_deposit_amount_less_than_zero(self):
        """Tests that depositing a negative amount raises a ValueError."""

        with self.assertRaises(ValueError):
            self.account.deposit(Decimal("-1.00"))

        self.assertEqual(self.balance, self.account.balance)

    def test_deposit_adds_to_balance(self):
        """Tests that a deposit increases the balance by the amount."""

        self.account.deposit(Decimal("100.01"))

        self.assertEqual(Decimal("6801.00"), self.account.balance)

    def test_withdraw_amount_less_than_zero(self):
        """Tests that withdrawing a negative amount raises a ValueError."""

        with self.assertRaises(ValueError):
            self.account.withdraw(Decimal("-1.00"))

        self.assertEqual(self.balance, self.account.balance)

    def test_withdraw_amount_greater_than_balance(self):
        """Tests that withdrawing more than the balance raises a ValueError."""

        with self.assertRaises(ValueError):
            self.account.withdraw(self.balance + Decimal("0.01"))

        self.assertEqual(self.balance, self.account.balance)

    def test_withdraw_subtracts_from_balance(self):
        """Tests that a withdrawal decreases the balance by the amount."""

        self.account.withdraw(Decimal("700.99"))

        self.assertEqual(Decimal("6000.00"), self.account.balance)


if __name__ == "__main__":
    unittest.main()
