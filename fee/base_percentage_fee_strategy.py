from fee.fee_strategy import feeStrategy
from decimal import Decimal


class BasePercentageFeeStrategy(feeStrategy):
    def __init__(self, base_fee: Decimal, percentage: Decimal):
        self.base_fee = base_fee
        self.percentage = percentage

    def get_fee(self, transaction_amount: Decimal) -> Decimal:
        if (transaction_amount * self.percentage <= self.base_fee):
            return self.base_fee
        else:
            return transaction_amount * self.percentage