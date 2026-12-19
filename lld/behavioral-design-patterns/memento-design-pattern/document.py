from document_memento import DocumentMemento as Memento

class Document:

    def __init__(self):
        self.__content = ""

    def write(self, content: str) -> None:
        self.__content += content

    def read(self) -> str:
        return self.__content

    def create_memento(self) -> Memento:
        return Memento(self.__content)

    def restore_from_memento(self, memento : Memento) -> None:
        self.__content = memento.get_content()