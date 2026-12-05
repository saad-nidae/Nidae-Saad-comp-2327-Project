"""
This module defines the unit tests for the AccountStatus enumeration.
This module includes the following tests:
    Enumeration values
        INACTIVE, ACTIVE, SUSPENDED and CLOSED are initialized with the values 0, 1, 2 and 3.
"""

__author__ = "Saad Nidae"
__version__ = "1.0.0"

import unittest

from account.account_status import AccountStatus


class TestAccountStatus(unittest.TestCase):
    """Unit tests for the AccountStatus enumeration."""

    def test_enumeration_value_initialized(self):
        """Tests that each status is initialized with its value."""

        self.assertEqual(0, AccountStatus.INACTIVE.value)
        self.assertEqual(1, AccountStatus.ACTIVE.value)
        self.assertEqual(2, AccountStatus.SUSPENDED.value)
        self.assertEqual(3, AccountStatus.CLOSED.value)


if __name__ == "__main__":
    unittest.main()
