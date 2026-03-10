from enum import Enum


class Wall(Enum):
    """Enum Class for directions value used for hex result"""
    NORTH = 1
    EAST = 2
    SOUTH = 4
    WEST = 8
