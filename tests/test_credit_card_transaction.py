"""
This module defines Unittest for CreditCardTransaction class, which represents a credit card transaction from a bank accounts.
This Odule includes the following tests:
    __init__ Method
        Transaction Id is a blank string.
        Amount is less than 0.
        Amount is 0.
        Initialize new instance.
    Fees Property
        Returns 2% of the transaction amount.
    Process
        Account has a status other than active.
        The sum of amount and fee is greater than the balance.
        Authorization code is a blank string.
        Transaction is processed.
    __str__ Method
        Returns string representation.
"""
import unittest
from decimal import Decimal
from account.bank_account import BankAccount
from account.account_status import AccountStatus
from transaction.credit_card_transaction import CreditCardTransaction
from transaction.transaction_status import TransactionStatus


class test_credit_card_transaction(unittest.TestCase):
    """Unit tests for the CreditCardTransaction class."""
    #In perpose to avoid redendancy, SetUp method will help providing ready-to-use variables and objects for tests.
    def setUp(self):
        #Setup code for bank transfer transaction tests
        self.account = BankAccount(102030, Decimal(4000),1020, AccountStatus.ACTIVE)
        self.authorization_code = "x7y8z9"
        self.transaction_id = "a1b2c3"
        self.amount = Decimal("100.00")
        self.test_transaction = CreditCardTransaction(self.transaction_id,self.amount, self.account, self.authorization_code)

    def test_credit_card_transaction_id_is_blank_string(self):
        """test with blank transaction id to raise and handle the error"""
        with self.assertRaises(ValueError) as context:#Catches the Error
            CreditCardTransaction("",self.amount, self.account, self.authorization_code)
        print(f'\n{context.exception}')

    def test_credit_card_transaction_amount_equal_zero(self):
        """test with blank transaction amount equal to zero to raise and handle the error"""
        with self.assertRaises(ValueError) as context:#Catches the Error
            CreditCardTransaction(self.transaction_id,Decimal("0.00"), self.account, self.authorization_code)
        print(f'\n{context.exception}')

    def test_credit_card_transaction_amount_less_than_zero(self):
        """test with negative transaction amount id to raise and handle the error"""
        with self.assertRaises(ValueError) as context:#Catches the Error
            CreditCardTransaction(self.transaction_id,Decimal("-10.00"), self.account, self.authorization_code)
        print(f'\n{context.exception}')

    def test_credit_card_transaction_id_is_new_instance(self):
        """test the new instance inisialization is successfull, and display the new instance"""
        new_transaction = CreditCardTransaction(self.transaction_id,self.amount, self.account, self.authorization_code)
        self.assertIsInstance(new_transaction, CreditCardTransaction) 
        print(f'\n the new instance is: \n {new_transaction}')

    def test_credit_card_transaction_two_percent_fee(self):
        """test the fee calculation is correct than display it
           Expected : $2.00
        """
        self.assertEqual(self.test_transaction.fees, self.amount * Decimal("0.02"))
        print(f'\n the 2% transaction fee: \n ${self.test_transaction.fees:,.2f}')

    def test_credit_card_transaction_process_account_not_active(self):
        """test with suspended account status to raise and handle the error"""
        self.account = BankAccount(102030, Decimal(4000),1020, AccountStatus.SUSPENDED)
        non_active_account_transaction = CreditCardTransaction(self.transaction_id,Decimal("10.00"), self.account, self.authorization_code)
        with self.assertRaises(ValueError) as context:#Catches the Error
            non_active_account_transaction.process()
        print(f'\n{context.exception}')

    def test_credit_card_transaction_process_authorization_is_blank(self):
            """test with blank authorization code to raise and handle the error"""
            blank_authorization_code_transaction = CreditCardTransaction(self.transaction_id,self.amount, self.account, "")
            with self.assertRaises(ValueError) as context:#Catches the Error
                blank_authorization_code_transaction.process()
            print(f'\n{context.exception}')

    def test_credit_cardt_transaction_amount_and_fee_greater_than_client_balance(self):
        """test with amount + fee > acount balance to raise and handle the error"""
        Bigger_than_account_balance_transaction = CreditCardTransaction(self.transaction_id,Decimal("4000"), self.account, self.authorization_code)
        with self.assertRaises(ValueError) as context:#Catches the Error
            Bigger_than_account_balance_transaction.process()
        print(f'\n{context.exception}')

    def test_credit_cardt_transaction_processed(self):
        """test successfull processed transaction and shoe its new status
           Expected : TransactionStatus.PROCESSED
        """
        self.test_transaction.process()
        self.assertEqual(self.test_transaction.status, TransactionStatus.PROCESSED)
        print(f'\n{self.test_transaction.status}')

    def test_credit_cardt_transaction__str__repesentation(self):
        """test the string representation of the object in accordance with the given output shape and structure"
           Expected : As 'expected_string'
        """
        expected_string = f'ID: {self.test_transaction.transaction_id}\nSTATUS: {self.test_transaction.status.name}\nAMOUNT: ${self.test_transaction.amount:,.2f}\nSOURCE ACCT: {self.test_transaction.account.account_id}\nAUTH CODE: {self.test_transaction.authorization_code}'
        self.assertEqual(str(self.test_transaction), expected_string)
        print("\n__str__ representation as: \n" + str(self.test_transaction))

    def tearDown(self):
        """Tear down the test environment after each test case."""
        #Helps setUp() to reset it self after every test run.
        return super().tearDown()
    
#Run the test if this script in executed directly
if __name__ == "__main__":
    unittest.main()