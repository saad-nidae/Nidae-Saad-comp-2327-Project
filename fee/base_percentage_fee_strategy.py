"""
This module defines the BasePercentageFeeStrategy class.
The fee is the base fee or a percentage of the transaction amount, whichever is higher.
BasePercentageFeeStrategy class attributes:
    base_fee: The minimum fee charged for a transaction.
    percentage: The percentage of the transaction amount charged as the fee.
The BasePercentageFeeStrategy class has the following methods:
    __init__: Initializes the base fee and the percentage of the fee.
    get_fee: Calculates the fee of a transaction.
"""

__author__ = "Saad Nidae"
__version__ = "1.0.0"

from decimal import Decimal

from fee.fee_strategy import FeeStrategy


class BasePercentageFeeStrategy(FeeStrategy):
    """Represents a fee that is never lower than a base fee."""

    def __init__(self, base_fee: Decimal, percentage: Decimal) -> None:
        """Initializes a new instance of the BasePercentageFeeStrategy class.

        Args:
            base_fee: The minimum fee charged for a transaction.
            percentage: The percentage of the transaction amount charged as the
                fee, for example Decimal("0.07") for 7%.
        """

        self.base_fee = base_fee
        self.percentage = percentage

    def get_fee(self, transaction_amount: Decimal) -> Decimal:
        """Calculates the fee of a transaction.

        Args:
            transaction_amount: The amount of the transaction.

        Returns:
            The base fee if the percentage of the transaction amount is less
            than or equal to the base fee, otherwise the percentage of the
            transaction amount.
        """

        percentage_fee = transaction_amount * self.percentage

        if percentage_fee <= self.base_fee:
            return self.base_fee

        return percentage_fee
