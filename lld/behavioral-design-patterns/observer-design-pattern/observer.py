from abc import ABC, abstractmethod

class INotification(ABC):
    @abstractmethod
    def notify(msg : str) -> None:
        pass