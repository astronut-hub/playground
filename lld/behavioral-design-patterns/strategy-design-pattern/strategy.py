from abc import ABC, abstractmethod

class IPaymentStrategy(ABC):
    @abstractmethod
    def pay(price : float) -> bool:
        pass