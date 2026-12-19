from document import Document
from history import History

class DocumentEditor:

    def __init__(self):
        self.__document = Document()
        self.__history = History()

    def write(self,content:str) -> None:
        self.__document.write(content)
        self.__history.add_memento(self.__document.create_memento())

    def read(self) -> None:
        print(self.__document.read())

    def undo(self) -> None:
        memento = self.__history.remove_memento()
        if memento is not None:
            self.__document.restore_from_memento(memento)

    def redo(self) -> None:
        memento = self.__history.restore_memento()
        if memento is not None:
            self.__document.restore_from_memento(memento)



def main() -> None:
    de : DocumentEditor = DocumentEditor()

    de.write("Hello")
    de.read()

    de.write(" ")

    de.write("World")
    de.read()

    de.write(" Mistake")
    de.read()

    de.undo()
    de.read()

    de.redo()
    de.read()

    de.undo()
    de.read()


if __name__ == "__main__":
    main()
