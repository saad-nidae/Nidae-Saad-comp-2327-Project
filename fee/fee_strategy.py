"""
This module defines the feeStrategy abstract class.
A fee strategy calculates the fee charged for a transaction (Strategy design pattern).
The feeStrategy class has the following methods:
    get_fee: Calculates the fee of a transaction. Must be implemented by subclasses.
"""

__author__ = "Saad Nidae"
__version__ = "1.0.0"

from abc import ABC, abstractmethod
from decimal import Decimal


class feeStrategy(ABC):
    """Represents the common interface of all fee strategies."""

    @abstractmethod
    def get_fee(self, transaction_amount: Decimal) -> Decimal:
        """Calculates the fee of a transaction.

        Args:
            transaction_amount: The amount of the transaction.

        Returns:
            The fee charged for the transaction.
        """

        pass
