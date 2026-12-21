from typing import List
from item import Song
from iterator import PlaylistIterator

class Playlist:
    def __init__(self, song_list: List[Song] = []) -> None:
        self._song_list: List[Song] = song_list

    def add_song(self, song: Song ) -> None:
        self._song_list.append(song)

    def get_playlist_iterator(self) -> None:
        return PlaylistIterator(self._song_list)