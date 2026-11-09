"""
Unit tests for the AccountStatus enumeration.
"""
import unittest
from account.account_status import AccountStatus

class test_account_status(unittest.TestCase):
    """Unit tests for the AccountStatus enumeration."""
    def test_enumeration_value_initialized(self):
        self.assertEqual(0,AccountStatus.INACTIVE.value)
        self.assertEqual(1,AccountStatus.ACTIVE.value)
        self.assertEqual(2,AccountStatus.SUSPENDED.value)
        self.assertEqual(3,AccountStatus.CLOSED.value)

if __name__=="__main__":
    unittest.main()
