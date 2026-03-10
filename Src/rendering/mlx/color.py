from dataclasses import dataclass


@dataclass
class Color:
    """Color Dataclass of rgba component of the colors used in Mlx"""

    r: int
    g: int
    b: int
    a: int

    def to_tuple(self) -> tuple[int, int, int]:
        """Method to return a tuple of the rgb component of the Color object"""
        return (self.r, self.g, self.b)
