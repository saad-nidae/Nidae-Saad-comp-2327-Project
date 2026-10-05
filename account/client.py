"""
This module defines the Client class.
The class includes methods for validating the email address and providing a string representation of the client.
Client class attributes:
    client_id: The unique identity of the client.
    name: The name of the client.
    email: The email address of the client.
The Client class has the following methods:
    email_validation: Validates the email address and raises a ValueError if it is not valid
    __str__: Returns a string representation of the Client object.
"""
# import the validate_email function and EmailNotValidError exception from the email_validator library
from email_validator import validate_email, EmailNotValidError

class Client:

    def __init__(self, client_id: int, name: str, email_adress: str) -> None:

        """ Initialize a new Client
        Args:

            client_id: The unique identity of the client.
            name: The name of the client.
            email: The email of the client.
        Raises:
            ValueError: if the email is not valid.
        """

        # Validate the client_id and name values
        if client_id <= 0:
            raise ValueError("client id must be a value greater than zero")
        name = name.strip()#remove whitespaces
        if not name:
            raise ValueError("name cannot be emptystring")
        
        self.__client_id = client_id
        self.__name = name

        # Validate the email address using the validate_email
        self.__email = self.email_validation(email_adress)

    # Define properties for client_id, name, and email
    @property
    def client_id(self) -> int:
        return self.__client_id

    @property
    def name(self) -> str:
        return self.__name

    @property
    def email(self) -> str:
        return self.__email

    # Define a method to validate the email address and handle exceptions
    def email_validation(self, email: str) -> str:
        try:
            valid = validate_email(email)
            return valid.email
        except EmailNotValidError as e:
            raise ValueError(f"Invalid email address: {e}")
        
    #override the __str__ method to provide a string representation of the Client object
    def __str__(self) -> str:
        return f"{self.__name} [{self.__client_id}] - {self.__email}"
        