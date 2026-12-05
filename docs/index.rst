BankAccount Manager API Documentation
=====================================

This page documents the packages and classes that make up the API of the
BankAccount Manager application: the bank accounts and clients, the
transactions, the fee strategies, the events and the user interface. The
packages and the classes are listed in alphabetical order.

account
-------

AccountStatus
~~~~~~~~~~~~~

.. autoclass:: account.account_status.AccountStatus

BankAccount
~~~~~~~~~~~

.. autoclass:: account.bank_account.BankAccount

Client
~~~~~~

.. autoclass:: account.client.Client

events
------

Event
~~~~~

.. autoclass:: events.event.Event

EventListener
~~~~~~~~~~~~~

.. autoclass:: events.event_listener.EventListener

LoggingListener
~~~~~~~~~~~~~~~

.. autoclass:: events.logging_listener.LoggingListener

fee
---

BasePercentageFeeStrategy
~~~~~~~~~~~~~~~~~~~~~~~~~

.. autoclass:: fee.base_percentage_fee_strategy.BasePercentageFeeStrategy

feeStrategy
~~~~~~~~~~~

.. autoclass:: fee.fee_strategy.feeStrategy

PercentageFeeStrategy
~~~~~~~~~~~~~~~~~~~~~

.. autoclass:: fee.percentage_fee_strategy.PercentageFeeStrategy

transaction
-----------

BankTransferTransaction
~~~~~~~~~~~~~~~~~~~~~~~

.. autoclass:: transaction.bank_transfer_transaction.BankTransferTransaction

CreditCardTransaction
~~~~~~~~~~~~~~~~~~~~~

.. autoclass:: transaction.credit_card_transaction.CreditCardTransaction

Transaction
~~~~~~~~~~~

.. autoclass:: transaction.transactions.Transaction

TransactionStatus
~~~~~~~~~~~~~~~~~

.. autoclass:: transaction.transaction_status.TransactionStatus

ui
--

AboutDialog
~~~~~~~~~~~

.. autoclass:: ui.about_dialog.AboutDialog

ClientServicesWindow
~~~~~~~~~~~~~~~~~~~~

.. autoclass:: ui.client_services_window.ClientServicesWindow

ClientTransactionDialog
~~~~~~~~~~~~~~~~~~~~~~~

.. autoclass:: ui.client_transaction_dialog.ClientTransactionDialog

ui.base
-------

MainWindow
~~~~~~~~~~

.. autoclass:: ui.base.main_window.MainWindow

TransactionDialog
~~~~~~~~~~~~~~~~~

.. autoclass:: ui.base.transaction_dialog.TransactionDialog
