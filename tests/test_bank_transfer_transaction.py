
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
        self.transaction_status = TransactionStatus.PENDING

    def test_bank_transfer_transaction_id_is_blank_string(self):
        with self.assertRaises(ValueError) as context:
            BankTransferTransaction("",self.amount, self.source_account, self.target_account)
        print(f'\n{context.exception}')

    def test_bank_transfer_transaction_amount_equal_zero(self):
        with self.assertRaises(ValueError) as context:
            BankTransferTransaction(self.transaction_id,Decimal("0.00"), self.source_account, self.target_account)
        print(f'\n{context.exception}')

    def test_bank_transfer_transaction_amount_less_than_zero(self):
        with self.assertRaises(ValueError) as context:
            BankTransferTransaction(self.transaction_id,Decimal("-10.00"), self.source_account, self.target_account)
        print(f'\n{context.exception}')

    def test_bank_transfer_transaction_id_is_new_instance(self):
        new_transaction = BankTransferTransaction(self.transaction_id,self.amount, self.source_account, self.target_account)
        self.assertIsInstance(new_transaction, BankTransferTransaction) 
        print(f'\n the new instance is: \n {new_transaction}')

    def tearDown(self):
        return super().tearDown()

if __name__ == "__main__":
    unittest.main()