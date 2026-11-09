"""
Defines the Event class that can be observed by event listeners.
"""
from events.event_listener import EventListener

class Event:
    """Represents an event that can be observed by event listeners."""

    def __init__(self):
        """Initializes the event with an empty list of listeners."""
        self.__listeners = []

    def add_listener(self,listner:EventListner)->None:
        """Adds a listener to the event."""
        self.__listeners.append(listner)

    def remove_listner(self,listner:EventListener)->None:
        """Removes a listener from the event."""
        if listner in self.__listeners: # Check if the listener is registered before removing
            self.__listeners.remove(listner)

    def notify(self, sender: object) -> None:
        """Notifies all registered listeners about the event."""
        for listener in self.__listeners:
            listener.update(sender)