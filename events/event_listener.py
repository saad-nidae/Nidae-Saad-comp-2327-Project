"""
This module defines the EventListener abstract class.
An event listener is an object that waits for, and responds to, events raised by other objects.
The EventListener class has the following methods:
    update: Handles an event raised by a sender. Must be implemented by subclasses.
"""

__author__ = "Saad Nidae"
__version__ = "1.0.0"

from abc import ABC, abstractmethod


class EventListener(ABC):
    """Represents the common interface of all event listeners."""

    @abstractmethod
    def update(self, sender: object) -> None:
        """Handles the event. Called when the event is raised.

        Args:
            sender: The object that raised the event.
        """

        pass
