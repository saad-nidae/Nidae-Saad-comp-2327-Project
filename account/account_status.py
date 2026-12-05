"""
This module defines the AccountStatus enumeration.
The AccountStatus enumeration has four possible values:
    INACTIVE
    ACTIVE
    SUSPENDED
    CLOSED
"""

__author__ = "Saad Nidae"
__version__ = "1.0.0"

from enum import Enum


class AccountStatus(Enum):
    """Represents the status of a bank account."""

    INACTIVE = 0
    ACTIVE = 1
    SUSPENDED = 2
    CLOSED = 3
