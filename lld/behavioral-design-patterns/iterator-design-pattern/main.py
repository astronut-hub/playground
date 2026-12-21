from item import Song
from iterable import Playlist
from iterator import PlaylistIterator

from typing import List

def main() -> None:
    song_list: List[Song] = [Song("song1"), Song("song2"), Song("song3"), Song("song3"), Song("song4")]
    playlist: Playlist = Playlist(song_list)

    playlist_iterator: PlaylistIterator = playlist.get_playlist_iterator()

    while playlist_iterator.has_next():
        print(playlist_iterator.next().get_name())


if __name__ == "__main__":
    main()