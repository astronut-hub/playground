from typing import List
from item import Song

class PlaylistIterator:
    def __init__(self, play_list: List[Song]) -> None:
        self._play_list: List[Song] = play_list
        self._pos: int = 0
        self._play_list_size: int = len(self._play_list)

    def has_next(self) -> bool:
        return True if self._pos < self._play_list_size else False

    def next(self) -> Song | None:
        if self.has_next:
            song: Song = self._play_list[self._pos]
            self._pos += 1
            return song
        else:
            return None

        
    

    