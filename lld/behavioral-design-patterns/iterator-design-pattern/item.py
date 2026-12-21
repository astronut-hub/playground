class Song:
    def __init__(self, song_name : str) -> None:
        self._song_name : str = song_name

    def get_name(self) -> str:
        return self._song_name