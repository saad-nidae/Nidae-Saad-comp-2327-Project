"""
This module defines Unittest for BankTransferTransaction class, which represents a bank transfer transaction between two bank accounts.
This Odule includes the following tests:
    __init__ Method
        Transaction Id is a blank string.
        Amount is less than 0.
        Amount is 0.
        Initialize new instance.
    Fees Property
        Returns base fee.
        Returns .7% of the transaction amount.
    Process
        Account has a status other than active.
        Target account has a status other than active.
        The sum of amount and fee is greater than the balance.
        Transaction is processed.
    __str__ Method
        Returns string representation.
"""
import unittest
from decimal import Decimal
from account.bank_account import BankAccount
from account.account_status import AccountStatus
from transaction.bank_transfer_transaction import BankTransferTransaction
from transaction.transaction_status import TransactionStatus


class Test_bank_Transfer_transaction(unittest.TestCase):
    def setUp(self):
        #Setup code for bank transfer transaction tests
        self.source_account = BankAccount(102030, Decimal(4000),1020, AccountStatus.ACTIVE)
        self.target_account = BankAccount(302010, Decimal(5000),3020, AccountStatus.ACTIVE)
        self.transaction_id = "a1b2c3"
        self.amount = Decimal("100.00")
        self.test_transaction = BankTransferTransaction(self.transaction_id,self.amount, self.source_account, self.target_account)

    def test_bank_transfer_transaction_id_is_blank_string(self):
        """test with blank transaction id to raise and handle the error"""
        with self.assertRaises(ValueError) as context:
            BankTransferTransaction("",self.amount, self.source_account, self.target_account)
        print(f'\n{context.exception}')

    def test_bank_transfer_transaction_amount_equal_zero(self):
        """test with blank transaction amount equal to zero to raise and handle the error"""
        with self.assertRaises(ValueError) as context:#Catches the Error
            BankTransferTransaction(self.transaction_id,Decimal("0.00"), self.source_account, self.target_account)
        print(f'\n{context.exception}')

    def test_bank_transfer_transaction_amount_less_than_zero(self):
        """test with negative transaction amount id to raise and handle the error"""
        with self.assertRaises(ValueError) as context:#Catches the Error
            BankTransferTransaction(self.transaction_id,Decimal("-10.00"), self.source_account, self.target_account)
        print(f'\n{context.exception}')

    def test_bank_transfer_transaction_id_is_new_instance(self):
        """test the new instance inisialization is successfull, and display the new instance"""
        new_transaction = BankTransferTransaction(self.transaction_id,self.amount, self.source_account, self.target_account)
        self.assertIsInstance(new_transaction, BankTransferTransaction) 
        print(f'\n the new instance is: \n {new_transaction}')

    def test_bank_transfer_transaction_seven_percent_fee(self):
        """test the fee calculation is correct than display it
           Expected : $7.00
        """
        self.assertGreater(self.test_transaction.fees, Decimal("1.00"))
        print(f'\n the 7% transaction fee: \n ${self.test_transaction.fees:,.2f}') 

    def test_bank_transfer_transaction_base_fee(self):
        """test the fee calculation is correct than display it
            Expected : $1.00
        """
        transaction_with_small_amout = BankTransferTransaction(self.transaction_id,Decimal("10.00"), self.source_account, self.target_account)
        self.assertLessEqual(transaction_with_small_amout.fees, Decimal("1.00"))
        print(f'\n the base fee is: \n ${self.test_transaction.fees:,.2f}') 

    def test_bank_transfer_transaction_process_account_not_active(self):
        """test with suspended account status to raise and handle the error"""
        self.source_account = BankAccount(102030, Decimal(4000),1020, AccountStatus.SUSPENDED)
        non_active_account_transaction = BankTransferTransaction(self.transaction_id,Decimal("10.00"), self.source_account, self.target_account)
        with self.assertRaises(ValueError) as context:#Catches the Error
            non_active_account_transaction.process()
        print(f'\n{context.exception}')

    def test_bank_transfer_transaction_process_target_account_not_active(self):
            """test with suspended target account status to raise and handle the error"""
            self.target_account = BankAccount(302010, Decimal(5000),1020, AccountStatus.SUSPENDED)
            non_active_target_account_transaction = BankTransferTransaction(self.transaction_id,self.amount, self.source_account, self.target_account)
            with self.assertRaises(ValueError) as context:#Catches the Error
                non_active_target_account_transaction.process()
            print(f'\n{context.exception}')

    def test_bank_transfert_transaction_amount_and_fee_greater_than_client_balance(self):
        """test with amount + fee > acount balance to raise and handle the error"""
        Bigger_than_account_balance_transaction = BankTransferTransaction(self.transaction_id,Decimal("4000"), self.source_account, self.target_account)
        with self.assertRaises(ValueError) as context:#Catches the Error
            Bigger_than_account_balance_transaction.process()
        print(f'\n{context.exception}')

    def test_bank_transfert_transaction_processed(self):
        """test successfull processed transaction and shoe its new status
           Expected : TransactionStatus.PROCESSED
        """
        self.test_transaction.process()
        self.assertEqual(self.test_transaction.status, TransactionStatus.PROCESSED)
        print(f'\n{self.test_transaction.status}')

    def test_bank_transfert_transaction__str__repesentation(self):
        """test the string representation of the object in accordance with the given output shape and structure"
           Expected : As 'expected_string'
        """
        expected_string = f'ID: {self.test_transaction.transaction_id}\nSTATUS: {self.test_transaction.status.name}\nAMOUNT: ${self.test_transaction.amount:,.2f}\nSOURCE ACCT: {self.test_transaction.account.account_id} --> TARGET ACCT: {self.test_transaction.target_account.account_id}'
        self.assertEqual(str(self.test_transaction), expected_string)
        print("\n__str__ representation as: \n" + str(self.test_transaction))

    def tearDown(self):
        """Tear down the test environment after each test case."""
        return super().tearDown()
    
#Run the test if this script in executed directly
if __name__ == "__main__":
    unittest.main()