"""
Defines the abstract base class for event listeners.
An event listener is an object that waits for and responds to events raised by other objects.
"""
from abc import ABC, abstractmethod

class EventListener(ABC):
    """Common interface for all event listeners."""

    @abstractmethod
    def update(self, sender: object)-> None:
        """Event handler: called when the event is raised."""
        pass