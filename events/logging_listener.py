"""
This module defines the LoggingListener class.
The class is an event listener that logs the transactions that were processed.
The LoggingListener class has the following methods:
    update: Prints the details of the transaction that was processed.
"""

__author__ = "Saad Nidae"
__version__ = "1.0.0"

from events.event_listener import EventListener
from transaction.transactions import Transaction


class LoggingListener(EventListener):
    """Represents an event listener that logs processed transactions."""

    def update(self, sender: object) -> None:
        """Prints the details of the transaction that was processed.

        Args:
            sender: The transaction that raised the event.

        Raises:
            TypeError: If the sender is not a Transaction.
        """

        if not isinstance(sender, Transaction):
            raise TypeError("sender must be a Transaction type")

        print("TRANSACTION PROCESSED")
        print("=" * 80)
        print(sender)
        print("-" * 80)
