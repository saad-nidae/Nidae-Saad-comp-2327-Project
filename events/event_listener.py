from abc import ABC, abstractmethod

class EventListner(ABC):
    """Common interface for all event listeners."""

    @abstractmethod
    def handle_event(self, sender: object)-> None:
        """Event handler: called when the event is raised."""
        pass