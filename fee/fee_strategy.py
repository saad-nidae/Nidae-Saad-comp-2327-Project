"""
Defines the abstract base class for fee strategies.
"""
from abc import ABC, abstractmethod
from decimal import Decimal

class feeStrategy(ABC):
    """Abstract base class for fee strategies.

    Subclasses must implement the get_fee method to calculate
    the fee based on the transaction amount.
    """
    @abstractmethod
    def get_fee(self, transaction_amount: Decimal)-> Decimal:
        """Calculates and returns the fee based on the transaction amount."""
        pass
