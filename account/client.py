"""
This module defines the Client class.
The class stores the details of a bank client and validates the client's email address.
Client class attributes:
    client_id: The unique identity of the client.
    name: The name of the client.
    email: The email address of the client.
The Client class has the following methods:
    __init__: Initializes a new client.
    email_validation: Validates an email address and returns it in its normalized form.
    __str__: Returns a string representation of the client.
"""

__author__ = "Saad Nidae"
__version__ = "1.0.0"

from email_validator import validate_email, EmailNotValidError


class Client:
    """Represents a client of the bank."""

    def __init__(self, client_id: int, name: str, email: str) -> None:
        """Initializes a new instance of the Client class.

        Args:
            client_id: The unique identity of the client.
            name: The name of the client.
            email: The email address of the client.

        Raises:
            ValueError: If the client id is not greater than zero, the name is
                blank or the email address is not valid.
        """

        if client_id <= 0:
            raise ValueError("client id must be a value greater than zero")

        name = name.strip()
        if not name:
            raise ValueError("name cannot be emptystring")

        self.__client_id = client_id
        self.__name = name
        self.__email = self.email_validation(email)

    @property
    def client_id(self) -> int:
        """Returns the unique identity of the client."""

        return self.__client_id

    @property
    def name(self) -> str:
        """Returns the name of the client."""

        return self.__name

    @property
    def email(self) -> str:
        """Returns the email address of the client."""

        return self.__email

    def email_validation(self, email: str) -> str:
        """Validates an email address.

        Args:
            email: The email address to validate.

        Returns:
            The email address in its normalized form.

        Raises:
            ValueError: If the email address is not valid.
        """

        try:
            valid = validate_email(email)
            return valid.email
        except EmailNotValidError as error:
            raise ValueError(f"Invalid email address: {error}")

    def __str__(self) -> str:
        """Returns a string representation of the client."""

        return f"{self.__name} [{self.__client_id}] - {self.__email}"
