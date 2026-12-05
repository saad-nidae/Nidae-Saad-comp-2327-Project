"""
This module defines the PercentageFeeStrategy class.
The fee is a percentage of the transaction amount.
PercentageFeeStrategy class attributes:
    percentage: The percentage of the transaction amount charged as the fee.
The PercentageFeeStrategy class has the following methods:
    __init__: Initializes the percentage of the fee.
    get_fee: Calculates the fee of a transaction.
"""

__author__ = "Saad Nidae"
__version__ = "1.0.0"

from decimal import Decimal

from fee.fee_strategy import FeeStrategy


class PercentageFeeStrategy(FeeStrategy):
    """Represents a fee calculated as a percentage of the transaction amount."""

    def __init__(self, percentage: Decimal) -> None:
        """Initializes a new instance of the PercentageFeeStrategy class.

        Args:
            percentage: The percentage of the transaction amount charged as the
                fee, for example Decimal("0.02") for 2%.
        """

        self.percentage = percentage

    def get_fee(self, transaction_amount: Decimal) -> Decimal:
        """Calculates the fee of a transaction.

        Args:
            transaction_amount: The amount of the transaction.

        Returns:
            The percentage of the transaction amount.
        """

        return transaction_amount * self.percentage
