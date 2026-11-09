from events.event_listener import EventListener
from transaction.transactions import Transaction


class LoggingListener(EventListener):
    def update(self, sender: object) -> None:
        if not isinstance(sender, Transaction):
            raise TypeError("sender must be a Transaction type")
        print("TRANSACTION PROCESSED")
        print("=" * 80)
        print(sender)
        print("-" * 80)