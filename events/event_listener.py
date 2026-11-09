"""
Defines the abstract base class for event listeners.
"""
from abc import ABC, abstractmethod

class EventListener(ABC):
    """Common interface for all event listeners."""

    @abstractmethod
    def update(self, sender: object)-> None:
        """Event handler: called when the event is raised."""
        pass