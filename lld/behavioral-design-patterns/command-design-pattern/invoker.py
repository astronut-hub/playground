from command import IMove

class Controller:
    def __init__(self):
        self._movements = {}

    def bind_button(self, button_name : str, movement : IMove) -> None:
        self._movements[button_name] = movement

    def press_button(self, button_name : str) -> None:
        if button_name in self._movements:
            self._movements[button_name].execute()