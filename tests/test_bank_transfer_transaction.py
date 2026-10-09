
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

    def test_bank_transfer_transaction_seven_percent_fee(self):
        self.assertGreater(self.test_transaction.fees, Decimal("1.00"))
        print(f'\n the 7% transaction fee: \n ${self.test_transaction.fees:,.2f}') 

    def test_bank_transfer_transaction_base_fee(self):
        transaction_with_small_amout = BankTransferTransaction(self.transaction_id,Decimal("10.00"), self.source_account, self.target_account)
        self.assertLessEqual(transaction_with_small_amout.fees, Decimal("1.00"))
        print(f'\n the base fee is: \n ${self.test_transaction.fees:,.2f}') 

    def test_bank_transfer_transaction_process_account_not_active(self):
        self.source_account = BankAccount(102030, Decimal(4000),1020, AccountStatus.SUSPENDED)
        non_active_account_transaction = BankTransferTransaction(self.transaction_id,Decimal("10.00"), self.source_account, self.target_account)
        with self.assertRaises(ValueError) as context:
            non_active_account_transaction.process()
        print(f'\n{context.exception}')

    def test_bank_transfer_transaction_process_target_account_not_active(self):
            self.target_account = BankAccount(302010, Decimal(5000),1020, AccountStatus.SUSPENDED)
            non_active_target_account_transaction = BankTransferTransaction(self.transaction_id,self.amount, self.source_account, self.target_account)
            with self.assertRaises(ValueError) as context:
                non_active_target_account_transaction.process()
            print(f'\n{context.exception}')

    def test_bank_transfert_transaction_amount_and_fee_greater_than_client_balance(self):
        Bigger_than_account_balance_transaction = BankTransferTransaction(self.transaction_id,Decimal("4000"), self.source_account, self.target_account)
        with self.assertRaises(ValueError) as context:
            Bigger_than_account_balance_transaction.process()
        print(f'\n{context.exception}')

    def test_bank_transfert_transaction_processed(self):
        self.test_transaction.process()
        self.assertEqual(self.test_transaction.status, TransactionStatus.PROCESSED)
        print(f'\n{self.test_transaction.status}')

    def test_bank_transfert_transaction__str__repesentation(self):
        expected_string = f'ID: {self.test_transaction.transaction_id}\nSTATUS: {self.test_transaction.status.name}\nAMOUNT: ${self.test_transaction.amount:,.2f}\nSOURCE ACCT: {self.test_transaction.account.account_id} --> TARGET ACCT: {self.test_transaction.target_account.account_id}'
        # print("this is the expected string \n" + expected_string)
        # print("\nthis is the actual string \n" + str(self.test_transaction))
        self.assertEqual(str(self.test_transaction), expected_string)
        print("\n__str__ representation as expected: \n" + str(self.test_transaction))

    def tearDown(self):
        return super().tearDown()

if __name__ == "__main__":
    unittest.main()