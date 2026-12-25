from abc import ABC, abstractmethod

class IUnit(ABC):
    @abstractmethod
    def size() -> None:
        pass

    @abstractmethod
    def display(indent: int) -> None:
        pass


class IFile(IUnit):
    def __init__(self, file_name: str, file_size: int):
        self._file_name: str = file_name
        self._file_size: int = file_size

class IFolder(IUnit):
    def __init__(self, folder_name: str):
        self._folder_name: str = folder_name
        self._units: list[IUnit] = []

class File(IFile):
    def __init__(self, name: str, size: int):
        super().__init__(file_name=name, file_size=size)

    @property
    def size(self) -> str:
        return self._file_size
    
    @property
    def name(self) -> str:
        return self._file_name

    def display(self, indent: int) -> None:
        print(f"{" " * indent} - {self.name} ({self.size}B)")

class Folder(IFolder):
    def __init__(self, name: str):
        super().__init__(folder_name=name)

    @property
    def size(self) -> None:
        return sum(unit.size for unit in self._units)

    @property
    def name(self) -> None:
        return self._folder_name

    def add_unit(self, unit: IUnit) -> None:
        self._units.append(unit)

    def remove_unit(self, unit: IUnit) -> None:
        self._units.remove(unit)

    def display(self,indent: int = 0) -> None:
        print(f"{" " * indent} + {self.name} / ({self.size}B)")
        for unit in self._units:
            unit.display(indent + 1)

def main() -> None:
    src = Folder(name="src")
    main = File(name="main.py", size=1200)
    app = Folder(name="app")

    src.add_unit(main)
    src.add_unit(app)

    server = File(name="server.py", size=800)
    logger = File(name="logger.py", size=200)

    app.add_unit(server)
    app.add_unit(logger)

    src.display()


if __name__ == "__main__":
    main()