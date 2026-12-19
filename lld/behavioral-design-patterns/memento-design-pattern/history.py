from document_memento import DocumentMemento as Memento

class History:
    def __init__(self):
        self.__mementos = []
        self.__redos = []

    def add_memento(self, memento: Memento) -> None:
        self.__mementos.append(memento)
        self.__redos.clear()


    def remove_memento(self) -> Memento | None:
        if not self.__mementos:
            return None
        
        else:
            if len(self.__mementos) == 1:
                self.__redos.append(self.__mementos.pop())
                return Memento("")

            else:
                self.__redos.append(self.__mementos.pop())
                return self.__mementos[-1]

    def restore_memento(self) -> Memento | None:
        if not self.__redos:
            return None

        memento = self.__redos.pop()
        self.__mementos.append(memento)
        return memento

