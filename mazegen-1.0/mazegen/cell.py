from typing import List, Optional
from .node import Node
from .wall import Wall


class Cell:
    """Represents a cell in the maze, with its position and walls."""

    node: Node
    """
    The node associated with this cell,
    containing its coordinates and state.
    """
    walls: set[Wall]
    """
    A set of Directions representing the walls that
    are currently closed for this cell.
    """
    parent: Optional["Cell"] = None

    def __init__(self, node: Node, walls: set[Wall] | None = None):
        self.node = node
        self.walls = (
            walls
            if walls is not None
            else {Wall.NORTH, Wall.EAST, Wall.SOUTH, Wall.WEST}
        )

    def open_wall(self, direction: Wall) -> None:
        """
        Open the wall in the given direction, if it is currently closed.
        If the wall is already open, this method does nothing.
        Args:
            direction (Directions): The direction of the wall to open.
        """
        if direction not in self.walls:
            return
        self.walls.remove(direction)

    def is_wall_closed(self, direction: Wall) -> bool:
        """
        Check if the wall in the given direction is closed.
        Args:
            direction (Directions): The direction of the wall to check.
        Returns:
            bool: True if the wall is closed, False if it is open.
        """
        return direction in self.walls

    def is_a_dead_end(self) -> bool:
        """
        Check if the cell is a dead end, meaning it has only one open wall.
        Returns:
            bool: True if the cell is a dead end, False otherwise.
        """
        return len(self.walls) == 3

    def get_open_walls(self) -> List[Wall]:
        """
        Get a list of directions where the walls are open (not closed).
        Returns:
            List[Directions]: A list of Directions where the walls are open.
        """
        return [direction for direction in Wall
                if not self.is_wall_closed(direction)]

    def get_closed_walls(self) -> List[Wall]:
        """
        Get a list of directions where the walls are closed.
        Returns:
            List[Directions]: A list of Directions where the walls are closed.
        """
        return [direction for direction in Wall
                if self.is_wall_closed(direction)]

    def to_hex_value(self) -> int:
        """
        Convert the cell's walls to a hexadecimal value for output encoding.
        The value is calculated by summing the values of the closed walls:
        - North wall contributes 1 (2^0)
        - East wall contributes 2 (2^1)
        - South wall contributes 4 (2^2)
        - West wall contributes 8 (2^3)
        Returns:
            int: The hexadecimal value representing the cell's walls.
        """
        value = 0
        for direction in self.walls:
            value += direction.value
        return value

    def get_available_directions(self) -> List[Wall]:
        """
        Get a list of directions where the walls are open (not closed).
        Returns:
            List[Directions]: A list of Directions where the walls are open.
        """
        directions = [direction for direction in Wall
                      if not self.is_wall_closed(direction)]
        return directions

    # The __hash__ and __eq__ methods are implemented
    # to allow using Cell instances in sets and as dictionary keys.
    # an hash is a way to uniquely identify an object based on its content
    # and equality is defined based on the coordinates of the cell
    # so 2 cells with the same coordinates are equal.
    def __hash__(self) -> int:
        return hash((self.node.x, self.node.y))

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Cell):
            return NotImplemented
        return self.node.x == other.node.x and self.node.y == other.node.y
