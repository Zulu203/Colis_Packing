from dataclasses import dataclass
from typing import Tuple

@dataclass
class Item:
    id: str
    length: float
    width: float
    height: float
    weight: float
    can_rotate: bool = True

    @property
    def volume(self) -> float:
        return self.length * self.width * self.height

@dataclass
class Container:
    id: str
    length: float
    width: float
    height: float
    max_weight: float

@dataclass
class Placement:
    item_id: str
    x: float
    y: float
    z: float
    dx: float
    dy: float
    dz: float
    orientation: Tuple[float, float, float]
