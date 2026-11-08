from fee.fee_strategy import feeStrategy
from decimal import Decimal

class PercentageFeeStrategy(feeStrategy):
    def __init__(self, percentage: Decimal):
        self.percentage = percentage
    
    def get_fee(self, transaction_amount: Decimal) -> Decimal:
        # Logic to calculate credit card transaction fees
        return transaction_amount * self.percentage # Example fee calculation (2% of the amount)