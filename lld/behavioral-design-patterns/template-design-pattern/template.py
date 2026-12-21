from abc import ABC, abstractmethod

class FileParser(ABC):
    def __init__(self, file_name : str):
        self._file_name = file_name

    def _open(self) -> None:
        print(f"Opening {self._file_name}")

    def _close(self) -> None:
        print(f"CLosing {self._file_name}")

    @abstractmethod
    def _parser(self) -> None:
        pass

    def parse(self) -> None:
        self._open()
        self._parser()
        self._close()