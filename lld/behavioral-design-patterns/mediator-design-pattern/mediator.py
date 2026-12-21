from __future__ import annotations
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from colleague import Airplane
from typing import List

class ControlTower:
    def __init__(self, airplanes: List[Airplane] = []):
        self._airplanes: List[Airplane] = airplanes

    def register_planes(self, airplanes: List[Airplane]) -> None:
        for plane in airplanes:
            self._airplanes.append(plane)

    def broadcast(self, msg: str, airplane : Airplane) -> None:
        for plane in self._airplanes:
            if plane is airplane:
                continue
            plane.receive(msg)