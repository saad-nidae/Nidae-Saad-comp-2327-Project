"""
This module defines the TransactionStatus enumeration, which represents the possible statuses of a transaction.
The TransactionStatus enumeration has three possible values:
    PENDING
    PROCESSED
    FAILED
"""
#import the Enum class from the enum module
from enum import Enum

class TransactionStatus(Enum):
    """Enumeration representing the possible statuses of a transaction."""
    # Define the possible statuses of a transaction
    PENDING = 1 
    PROCESSED = 2
    FAILED = 3