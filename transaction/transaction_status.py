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

    PENDING = 1
    PROCESSED = 2
    FAILED = 3
