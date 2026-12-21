from enum import Enum
from typing import ClassVar
from threading import Lock

class Level(str,Enum):
    INFO = "INFO"
    DEBUG = "DEBUG"
    ERROR = "ERROR"

class Logger:
    _instance: ClassVar[Logger | None] = None
    _lock: ClassVar[Lock] = Lock()

    def __new__(cls):
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    cls._instance = super().__new__(cls)
        
        return cls._instance

    @property
    def level(self) -> str:
        return self._level
    
    @level.setter
    def level(self, lvl: str = "INFO") -> None:
        self._level = Level(lvl)


    def log(self,msg: str) -> None:
        print(f"{self.level.value}: {msg}")


if __name__ == "__main__":
    logger = Logger()

    logger.level = "INFO"
    logger.log("This is for simulation.")

    logger2 = Logger()

    print(logger is logger2)
