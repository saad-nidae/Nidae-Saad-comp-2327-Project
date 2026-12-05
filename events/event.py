"""
This module defines the Event class.
An event keeps a list of listeners and notifies them when it is raised.
Event class attributes:
    listeners: The event listeners that are notified when the event is raised.
The Event class has the following methods:
    __init__: Initializes a new event without listeners.
    add_listener: Adds a listener to the event.
    remove_listener: Removes a listener from the event.
    notify: Notifies all the listeners that the event was raised.
"""

__author__ = "Saad Nidae"
__version__ = "1.0.0"

from events.event_listener import EventListener


class Event:
    """Represents an event that can be observed by event listeners."""

    def __init__(self) -> None:
        """Initializes a new instance of the Event class without listeners."""

        self.__listeners = []

    def add_listener(self, listener: EventListener) -> None:
        """Adds a listener to the event.

        Args:
            listener: The listener to add.
        """

        self.__listeners.append(listener)

    def remove_listener(self, listener: EventListener) -> None:
        """Removes a listener from the event. Nothing happens if the listener is not registered.

        Args:
            listener: The listener to remove.
        """

        if listener in self.__listeners:
            self.__listeners.remove(listener)

    def notify(self, sender: object) -> None:
        """Notifies all the listeners that the event was raised.

        Args:
            sender: The object that raised the event.
        """

        for listener in self.__listeners:
            listener.update(sender)
