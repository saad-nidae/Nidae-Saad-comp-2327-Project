"""
Implements a fee strategy that calculates the fee
based on a percentage of the transaction amount.
"""
from fee.fee_strategy import feeStrategy
from decimal import Decimal

class PercentageFeeStrategy(feeStrategy):
    """Calculates the fee based on a percentage of the transaction amount."""

    def __init__(self, percentage: Decimal):
        """Initializes the percentage for the fee calculation."""
        self.percentage = percentage
    
    def get_fee(self, transaction_amount: Decimal) -> Decimal:
        """Calculates and returns the fee based on the transaction amount."""
        # Logic to calculate credit card transaction fees
        return transaction_amount * self.percentage # Example fee calculation (2% of the amount)