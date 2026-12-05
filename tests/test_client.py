"""
This module defines the unit tests for the Client class.
This module includes the following tests:
    __init__ Method
        Client id is zero.
        Client id is less than zero.
        Name is a blank string.
        Name contains only whitespace.
        Email address is not valid.
        Initialize new instance.
        Name is stripped of leading and trailing whitespace.
    __str__ Method
        Returns string representation.
"""

__author__ = "Saad Nidae"
__version__ = "1.0.0"

import unittest

from account.client import Client


class TestClient(unittest.TestCase):
    """Unit tests for the Client class."""

    def setUp(self):
        """Sets up the valid values used by the tests."""

        self.client_id = 1009
        self.name = "Saad Nidae"
        self.email = "snidae@rrc.ca"

    def test_client_id_is_zero(self):
        """Tests that a client id of zero raises a ValueError."""

        with self.assertRaises(ValueError):
            Client(0, self.name, self.email)

    def test_client_id_is_less_than_zero(self):
        """Tests that a negative client id raises a ValueError."""

        with self.assertRaises(ValueError):
            Client(-1, self.name, self.email)

    def test_name_is_blank_string(self):
        """Tests that a blank name raises a ValueError."""

        with self.assertRaises(ValueError):
            Client(self.client_id, "", self.email)

    def test_name_is_whitespace_only(self):
        """Tests that a name with only whitespace raises a ValueError."""

        with self.assertRaises(ValueError):
            Client(self.client_id, "   ", self.email)

    def test_email_is_not_valid(self):
        """Tests that an invalid email address raises a ValueError."""

        with self.assertRaises(ValueError):
            Client(self.client_id, self.name, "not-an-email")

    def test_init_new_instance(self):
        """Tests that a new instance is initialized with the values given."""

        client = Client(self.client_id, self.name, self.email)

        self.assertEqual(self.client_id, client.client_id)
        self.assertEqual(self.name, client.name)
        self.assertEqual(self.email, client.email)

    def test_name_is_stripped(self):
        """Tests that leading and trailing whitespace is removed from the name."""

        client = Client(self.client_id, "  Saad Nidae  ", self.email)

        self.assertEqual("Saad Nidae", client.name)

    def test_str_representation(self):
        """Tests the string representation of the client.

        Expected: Saad Nidae [1009] - snidae@rrc.ca
        """

        client = Client(self.client_id, self.name, self.email)

        self.assertEqual("Saad Nidae [1009] - snidae@rrc.ca", str(client))


if __name__ == "__main__":
    unittest.main()
