"""
Implements a fee strategy that calculates the fee
based on a base fee and a percentage of the transaction amount.
"""
from fee.fee_strategy import feeStrategy
from decimal import Decimal


class BasePercentageFeeStrategy(feeStrategy):
    """Calculates the fee based on a base fee and a percentage of the transaction amount.
    Attributes:
        base_fee (Decimal): The fixed base fee.
        percentage (Decimal): The percentage fee applied to the transaction amount.
    """
    def __init__(self, base_fee: Decimal, percentage: Decimal):
        """Initializes the base fee and percentage for the fee calculation."""
        self.base_fee = base_fee
        self.percentage = percentage

    def get_fee(self, transaction_amount: Decimal) -> Decimal:
        """Calculates and returns the fee based on the transaction amount."""
        if (transaction_amount * self.percentage <= self.base_fee): # If the calculated percentage fee is less than or equal to the base fee, use the base fee.
            return self.base_fee
        else:
            return transaction_amount * self.percentage