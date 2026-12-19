from abc import ABC, abstractmethod

class IMove(ABC):
    @abstractmethod
    def execute() -> None:
        pass