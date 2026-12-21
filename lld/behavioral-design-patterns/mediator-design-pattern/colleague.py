from __future__ import annotations
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from mediator import ControlTower

class Airplane():
    def __init__(self, control_tower : ControlTower, airplane_initials: str, airplane_code: str) -> None:
        self._airplane_initials: str = airplane_initials
        self._airplane_code: str = airplane_code
        self._airplane_identifier: str = self._airplane_initials + "-" + self._airplane_code
        self._control_tower: ControlTower = control_tower

    def transmit(self, msg: str) -> None:
        message : str = f"Message from {self._airplane_identifier}: " + msg
        self._control_tower.broadcast(message, self)

    def receive(self, msg: str) -> None:
        msg += f"received by {self._airplane_identifier}"
        print(msg)
