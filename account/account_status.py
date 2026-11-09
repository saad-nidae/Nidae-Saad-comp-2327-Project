"""
This module defines the AccountStatus enumeration. 
The AccountStatus enumeration has four possible values:
    INACTIVE
    ACTIVE
    SUSPENDED
    CLOSED 
"""
from enum import Enum
# Define the AccountStatus enumeration
class AccountStatus(Enum):
    """Enumeration representing the status of a bank account."""
    INACTIVE = 0
    ACTIVE = 1
    SUSPENDED = 2
    CLOSED = 3
    