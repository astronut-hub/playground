from typing import List
from observer import INotification

class Message:
    def __init__(self, msg : str):
        self.__msg = msg
        self.__observers : List[INotification] = []

    def add_observer(self, observer : INotification):
        self.__observers.append(observer)

    def remove_observer(self, observer : INotification):
        self.__observers.remove(observer)

    def notify_observers(self) -> None:
        for observer in self.__observers:
            observer.notify(self.__msg)