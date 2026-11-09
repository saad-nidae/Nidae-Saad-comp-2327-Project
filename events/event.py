from events.event_listener import EventListener

class Event:
    """Represents an event that can be observed by event listeners."""

    def __init__(self):
        self.__listeners = []

    def add_listner(self,listner:EventListner)->None:
        self.__listeners.append(listner)

    def remove_listner(self,listner:EventListener)->None:
        if listner in self.__listeners:
            self.__listeners.remove(listner)

    def notify(self, sender: object) -> None:
        for listener in self.__listeners:
            listener.update(sender)