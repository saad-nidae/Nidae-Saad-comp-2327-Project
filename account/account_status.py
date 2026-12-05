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
    #: The account is open but is not in use.
    INACTIVE = 0
    #: The account is currently active and in use.
    ACTIVE = 1
    #: The account has been temporarily suspended.
    SUSPENDED = 2
    #: The account has been permanently closed.
    CLOSED = 3
