from command import IMove
from receiver import Player
from invoker import Controller

class MoveForward(IMove):
    def __init__(self, player: Player) -> None:
        self._player : Player = player

    def execute(self) -> None:
        self._player.move_forward()


class MoveBackward(IMove):
    def __init__(self, player: Player) -> None:
        self._player : Player = player

    def execute(self) -> None:
        self._player.move_backward()


class MoveRight(IMove):
    def __init__(self, player: Player) -> None:
        self._player : Player = player

    def execute(self) -> None:
        self._player.move_right()


class MoveLeft(IMove):
    def __init__(self, player: Player) -> None:
        self._player : Player = player

    def execute(self) -> None:
        self._player.move_left()



def main() -> None:
    controller : Controller = Controller()
    player : Player = Player()

    mf : Player = MoveForward(player)
    mb : Player = MoveBackward(player)
    mr : Player = MoveRight(player)
    ml : Player = MoveLeft(player)

    controller.bind_button("A",ml)
    controller.bind_button("D",mr)
    controller.bind_button("W",mf)
    controller.bind_button("S",mb)


    controller.press_button("A")
    controller.press_button("S")
    controller.press_button("D")
    controller.press_button("W")



if __name__ == "__main__":
    main()