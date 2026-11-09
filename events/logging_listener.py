"""
Implements an event listener that logs transaction processing events.
"""
from events.event_listener import EventListener
from transaction.transactions import Transaction

class LoggingListener(EventListener):
    """Logs transaction processing events."""

    def update(self, sender: object) -> None:
        """Handles the event by logging the transaction details."""
        if not isinstance(sender, Transaction): # Ensure the sender is a Transaction instance
            raise TypeError("sender must be a Transaction type")
        print("TRANSACTION PROCESSED")
        print("=" * 80) # Separator line for better readability of logs
        print(sender)
        print("-" * 80)