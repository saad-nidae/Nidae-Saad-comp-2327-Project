"""
This module defines the ClientServicesWindow class.

ClientServicesWindow class attributes:
    clients: The list of all clients and their accounts in the system.
    current_client: The data of the client displayed in the window. The list
        is empty when no client is displayed.
        
The ClientServicesWindow class has the following methods:
    __init__: Initializes the window and its widgets.
    load_client_data: Returns the clients and their accounts in the system.
    find_client: Returns the data of the client with a client number.
    get_status: Returns the account status of an account.
    add_account_row: Adds an account to the accounts table.
    reset_search_results: Returns the search results to their initial state.
    search_button_clicked: Looks up the client and displays the results.
    account_row_double_clicked: Shows the transaction dialog for an account.
    clear_action_triggered: Clears the search and the search results.
    about_action_triggered: Shows the about dialog.
"""

__author__ = "Saad Nidae"
__version__ = "1.0.0"

from decimal import Decimal

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QTableWidgetItem

from account.account_status import AccountStatus
from account.bank_account import BankAccount
from account.client import Client

from ui.about_dialog import AboutDialog
from ui.base.main_window import MainWindow
from ui.client_transaction_dialog import ClientTransactionDialog, format_currency

class ClientServicesWindow(MainWindow):
    """Represents the main window used by tellers to look up clients."""

    def __init__(self) -> None:
        """Initializes a new instance of the ClientServicesWindow class."""

        super().__init__()

        self.setWindowTitle("PiXELL-River Financial :: Client Services")

        # On macOS the native menu bar moves "Exit" and "About" into the app menu
        # and hides the menus left empty. Keep the menu bar inside the window.
        self.menuBar().setNativeMenuBar(False)

        self.__clients = self.__load_client_data()
        self.__current_client = []

        # Menu actions
        self._exit_action.triggered.connect(self.close)
        self._clear_action.triggered.connect(self.__clear_action_triggered)
        self._about_action.triggered.connect(self.__about_action_triggered)

        # Search
        self._client_number_line_edit.textChanged.connect(self.__reset_search_results)
        self._search_button.clicked.connect(self.__search_button_clicked)

        # Accounts table
        self._account_table.itemDoubleClicked.connect(self.__account_row_double_clicked)

        self.__reset_search_results()

    def __load_client_data(self) -> list:
        """Returns the clients, and their accounts, in the system.

        A client is a list structured as:
            [client id, first name, last name, email, [accounts]]
        An account is a list structured as:
            [account id, client id, balance, status]
        The status is a digit matching a value of the AccountStatus enumeration:
        0 is INACTIVE, 1 is ACTIVE, 2 is SUSPENDED and 3 is CLOSED.

        Returns:
            The list of all clients and their accounts.
        """

        return [
            ["1001", "Avery", "Thompson", "avery.thompson@gmail.com",
             [["10000001", "1001", "2500.00", "1"],
              ["10000002", "1001", "150.75", "2"]]],
            ["1002", "Jordan", "Lee", "jordan.lee@outlook.com",
             [["20000001", "1002", "12000.50", "1"]]],
            ["1003", "Priya", "Sharma", "priya.sharma@yahoo.com",
             [["30000001", "1003", "480.00", "1"],
              ["30000002", "1003", "0.00", "0"]]],
            ["1004", "Marcus", "Bell", "marcus.bell@icloud.com",
             [["40000001", "1004", "75.10", "1"],
              ["40000002", "1004", "3300.00", "3"]]],
        ]

    def __find_client(self, client_number: str) -> list:
        """Returns the data of the client with the client number.

        Args:
            client_number: The client number to search for.

        Returns:
            The client data, or an empty list if the client is not found.
        """

        for client in self.__clients:
            if client[0] == client_number:
                return client

        return []

    def __get_status(self, account_data: list) -> AccountStatus:
        """Returns the account status of an account.

        Args:
            account_data: The data of the account.

        Returns:
            The AccountStatus matching the status digit in the account data.
        """

        return AccountStatus(int(account_data[3]))

    def __add_account_row(self, account_data: list) -> None:
        """Adds a row to the accounts table for an account.

        Args:
            account_data: The data of the account to add.
        """

        row = self._account_table.rowCount()
        self._account_table.insertRow(row)

        number_item = QTableWidgetItem(account_data[0])
        number_item.setTextAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter)

        balance_item = QTableWidgetItem(format_currency(Decimal(account_data[2])))
        balance_item.setTextAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)

        status_item = QTableWidgetItem(self.__get_status(account_data).name.upper())
        status_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)

        self._account_table.setItem(row, 0, number_item)
        self._account_table.setItem(row, 1, balance_item)
        self._account_table.setItem(row, 2, status_item)

    def __reset_search_results(self) -> None:
        """Returns the search results to their initial state."""

        self._name_label.clear()
        self._email_label.clear()
        self._search_error_label.clear()
        self._search_error_label.setVisible(False)
        self._search_button.setEnabled(True)
        self._account_table.setRowCount(0)
        self.__current_client = []
        self._client_number_line_edit.setFocus()

    def __search_button_clicked(self) -> None:
        """Looks up the client and displays their details and accounts."""

        self._client_number_line_edit.setFocus()
        self._client_number_line_edit.selectAll()

        client = self.__find_client(self._client_number_line_edit.text().strip())

        if not client:
            self._search_error_label.setText("Client not found")
            self._search_error_label.setVisible(True)
            return

        self.__current_client = client
        self._search_button.setEnabled(False)
        self._name_label.setText(f"{client[1]} {client[2]}")
        self._email_label.setText(client[3])

        for account_data in client[4]:
            self.__add_account_row(account_data)

    def __account_row_double_clicked(self, item: QTableWidgetItem) -> None:
        """Shows the transaction dialog for the double clicked account.

        The dialog is only shown if the account is active. When the dialog is
        closed with a status of 0, the balance in the table is updated.

        Args:
            item: The table item that was double clicked.
        """

        if not self.__current_client:
            return

        row = item.row()
        account_data = self.__current_client[4][row]
        status = self.__get_status(account_data)

        if status != AccountStatus.ACTIVE:
            return

        owner = Client(int(self.__current_client[0]),
                       f"{self.__current_client[1]} {self.__current_client[2]}",
                       self.__current_client[3])
        account = BankAccount(int(account_data[0]), Decimal(account_data[2]), owner, status)

        dialog = ClientTransactionDialog(account)

        if dialog.exec() == 0:
            # Keep the client data in sync so a new search shows the updated balance.
            account_data[2] = str(account.balance)
            self._account_table.item(row, 1).setText(format_currency(account.balance))

    def __clear_action_triggered(self) -> None:
        """Clears the client number and resets the search results."""

        self._client_number_line_edit.clear()
        # clear() does not emit textChanged when the text is already empty.
        self.__reset_search_results()

    def __about_action_triggered(self) -> None:
        """Shows the about dialog."""

        AboutDialog(self).exec()
