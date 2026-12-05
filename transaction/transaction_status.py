"""
This module defines the TransactionStatus enumeration.
The TransactionStatus enumeration has three possible values:
    PENDING
    PROCESSED
    FAILED
"""

__author__ = "Saad Nidae"
__version__ = "1.0.0"

from enum import Enum


class TransactionStatus(Enum):
    """Represents the status of a transaction."""
    #: The transaction is pending and has not been processed yet.
    PENDING = 1
    #: The transaction has been successfully processed.
    PROCESSED = 2
    #: The transaction has failed.
    FAILED = 3
