from mediator import ControlTower
from colleague import Airplane
from typing import List

def main() -> None:
    ct = ControlTower()
    airplanes: List[Airplane] = [Airplane(ct,"IND","5616"), Airplane(ct,"AIR","5602"), Airplane(ct,"EMR","6106"), Airplane(ct,"QTR","7199")]

    ct.register_planes(airplanes=airplanes)

    airplanes[0].transmit("I am proceeding for landing ")
    print("--------------------------------------------")
    airplanes[2].transmit("Flight delayed due to a early landing of previous plane ")
    

if __name__ == "__main__":
    main()