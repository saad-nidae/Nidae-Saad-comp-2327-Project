"""
This module defines the ClientTransactionDialog class.

ClientTransactionDialog class attributes:
    account: The BankAccount being processed.

The module has the following function:
    format_currency: Returns an amount formatted as currency.

The ClientTransactionDialog class has the following methods:
    __init__: Initializes the dialog and its widgets.
    is_valid_amount: Determines if the text entered is a valid amount.
    confirm_transaction: Asks the user to confirm the transaction.
    process_button_clicked: Validates the input and processes the transaction.
"""

__author__ = "Saad Nidae"
__version__ = "1.0.0"

from decimal import Decimal, InvalidOperation

from PySide6.QtWidgets import QMessageBox

from account.bank_account import BankAccount

from ui.base.transaction_dialog import TransactionDialog

def format_currency(amount: Decimal) -> str:
    """Returns an amount formatted as currency.

    Args:
        amount: The amount to format.

    Returns:
        The amount as text with a dollar sign, thousands separators and two
        decimal places, for example $1,000.00.
    """

    return f"${amount:,.2f}"

class ClientTransactionDialog(TransactionDialog):
    """Represents a dialog used to process a transaction on a bank account."""

    def __init__(self, account: BankAccount) -> None:
        """Initializes a new instance of the ClientTransactionDialog class.

        Args:
            account: The BankAccount to process the transaction on.
        """

        super().__init__()

        self.setWindowTitle("PiXELL-River Financial :: Account Transaction")

        self.__account = account

        self._account_number_label.setText(str(account.account_id))
        self._current_balance_label.setText(format_currency(account.balance))

        self._transaction_type_combobox.setCurrentIndex(-1)
        self._transaction_type_combobox.setFocus()
        self._amount_line_edit.clear()
        self._transaction_error_label.clear()

        self._process_transaction_button.clicked.connect(self.__process_button_clicked)

    def __is_valid_amount(self, text: str) -> bool:
        """Determines if the text entered is a valid amount.

        A valid amount is a number greater than zero with at most two decimal places.

        Args:
            text: The text entered by the user.

        Returns:
            True if the text is a valid amount, otherwise False.
        """

        try:
            amount = Decimal(text.strip())
        except InvalidOperation:
            return False

        return amount.is_finite() and amount > 0 and amount.as_tuple().exponent >= -2

    def __confirm_transaction(self, transaction_type: str, amount: Decimal) -> int:
        """Asks the user to confirm the transaction.

        Args:
            transaction_type: The type of the transaction.
            amount: The amount of the transaction.

        Returns:
            The button chosen by the user: Yes, No or Cancel.
        """

        message_box = QMessageBox(self)
        message_box.setWindowTitle("Process Transaction")
        message_box.setIcon(QMessageBox.Icon.Question)
        message_box.setText(f"{transaction_type} {format_currency(amount)}\n"
                            "Complete this transaction?")
        message_box.setStandardButtons(QMessageBox.StandardButton.Yes
                                       | QMessageBox.StandardButton.No
                                       | QMessageBox.StandardButton.Cancel)
        message_box.setDefaultButton(QMessageBox.StandardButton.Cancel)

        return message_box.exec()

    def __process_button_clicked(self) -> None:
        """Validates the input, confirms with the user, then processes the transaction.

        The dialog closes with a status of 0 if the transaction is processed or
        declined, and with a status of 1 if an error occurs while processing.
        """

        if self._transaction_type_combobox.currentIndex() < 0:
            self._transaction_error_label.setText("Please choose a transaction type.")
            return

        if not self.__is_valid_amount(self._amount_line_edit.text()):
            self._transaction_error_label.setText("Please enter a valid amount.")
            return

        self._transaction_error_label.clear()

        amount = Decimal(self._amount_line_edit.text().strip())
        transaction_type = self._transaction_type_combobox.currentText()
        choice = self.__confirm_transaction(transaction_type, amount)

        if choice == QMessageBox.StandardButton.Cancel:
            return

        if choice == QMessageBox.StandardButton.No:
            self.done(0)
            return

        try:
            if transaction_type == "Deposit":
                self.__account.deposit(amount)
            else:
                self.__account.withdraw(amount)
        except ValueError:
            QMessageBox.critical(self,
                                 "Transaction Error!",
                                 "An error occurred while processing the transaction.")
            self.done(1)
            return

        self.done(0)
