from abc import ABC, abstractmethod

class IOrderState(ABC):
    @abstractmethod
    def pay(self) -> str:
        pass

    @abstractmethod
    def ship(self) -> str:
        pass

    @abstractmethod
    def cancel(self) -> str:
        pass