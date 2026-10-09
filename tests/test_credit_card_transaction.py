
import unittest
from decimal import Decimal
from account.bank_account import BankAccount
from account.account_status import AccountStatus
from transaction.credit_card_transaction import CreditCardTransaction
from transaction.transaction_status import TransactionStatus


class test_credit_card_transaction(unittest.TestCase):
    def setUp(self):
        #Setup code for bank transfer transaction tests
        self.account = BankAccount(102030, Decimal(4000),1020, AccountStatus.ACTIVE)
        self.authorization_code = "x7y8z9"
        self.transaction_id = "a1b2c3"
        self.amount = Decimal("100.00")
        self.test_transaction = CreditCardTransaction(self.transaction_id,self.amount, self.account, self.authorization_code)

    def test_credit_card_transaction_id_is_blank_string(self):
        with self.assertRaises(ValueError) as context:
            CreditCardTransaction("",self.amount, self.account, self.authorization_code)
        print(f'\n{context.exception}')

    def test_credit_card_transaction_amount_equal_zero(self):
        with self.assertRaises(ValueError) as context:
            CreditCardTransaction(self.transaction_id,Decimal("0.00"), self.account, self.authorization_code)
        print(f'\n{context.exception}')

    def test_credit_card_transaction_amount_less_than_zero(self):
        with self.assertRaises(ValueError) as context:
            CreditCardTransaction(self.transaction_id,Decimal("-10.00"), self.account, self.authorization_code)
        print(f'\n{context.exception}')

    def test_credit_card_transaction_id_is_new_instance(self):
        new_transaction = CreditCardTransaction(self.transaction_id,self.amount, self.account, self.authorization_code)
        self.assertIsInstance(new_transaction, CreditCardTransaction) 
        print(f'\n the new instance is: \n {new_transaction}')

    def test_credit_card_transaction_seven_percent_fee(self):
        self.assertEqual(self.test_transaction.fees, self.amount * Decimal("0.02"))
        print(f'\n the 2% transaction fee: \n ${self.test_transaction.fees:,.2f}')

    def test_credit_card_transaction_process_account_not_active(self):
        self.account = BankAccount(102030, Decimal(4000),1020, AccountStatus.SUSPENDED)
        non_active_account_transaction = CreditCardTransaction(self.transaction_id,Decimal("10.00"), self.account, self.authorization_code)
        with self.assertRaises(ValueError) as context:
            non_active_account_transaction.process()
        print(f'\n{context.exception}')

    def test_credit_card_transaction_process_authorization_is_blank(self):
            blank_authorization_code_transaction = CreditCardTransaction(self.transaction_id,self.amount, self.account, "")
            with self.assertRaises(ValueError) as context:
                blank_authorization_code_transaction.process()
            print(f'\n{context.exception}')

    def test_credit_cardt_transaction_amount_and_fee_greater_than_client_balance(self):
        Bigger_than_account_balance_transaction = CreditCardTransaction(self.transaction_id,Decimal("4000"), self.account, self.authorization_code)
        with self.assertRaises(ValueError) as context:
            Bigger_than_account_balance_transaction.process()
        print(f'\n{context.exception}')

    def test_credit_cardt_transaction_processed(self):
        self.test_transaction.process()
        self.assertEqual(self.test_transaction.status, TransactionStatus.PROCESSED)
        print(f'\n{self.test_transaction.status}')

    def test_credit_cardt_transaction__str__repesentation(self):
        expected_string = f'ID: {self.test_transaction.transaction_id}\nSTATUS: {self.test_transaction.status.name}\nAMOUNT: ${self.test_transaction.amount:,.2f}\nSOURCE ACCT: {self.test_transaction.account.account_id}\nAUTH CODE: {self.test_transaction.authorization_code}'
        self.assertEqual(str(self.test_transaction), expected_string)
        print("\n__str__ representation as: \n" + str(self.test_transaction))

    def tearDown(self):
        return super().tearDown()

if __name__ == "__main__":
    unittest.main()