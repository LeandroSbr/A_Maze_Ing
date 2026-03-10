from .wall import Wall


class DirectionsHelper:
    """Class to get different data from directions"""

    @staticmethod
    def get_direction_delta(direction: Wall) -> tuple[int, int]:
        """Get the change in x and y coordinates corresponding to a
        given direction.
        Args:
            direction (Wall): The direction for which to get the delta.
        Returns:
            tuple[int, int]: A tuple (dx, dy) representing the change in x
            and y coordinates for the given direction.
        """
        if direction == Wall.NORTH:
            return (0, 1)
        elif direction == Wall.SOUTH:
            return (0, -1)
        elif direction == Wall.EAST:
            return (1, 0)
        elif direction == Wall.WEST:
            return (-1, 0)

    @staticmethod
    def get_direction_from_delta(delta: tuple[int, int]) -> Wall:
        """
        Get the direction corresponding to a given change in x and y
        coordinates.
        Args:
            delta (tuple[int, int]): A tuple (dx, dy) representing the change
            in x and y coordinates.
        Returns:
            Wall: The direction corresponding to the given delta.
        """
        dx, dy = delta
        if dx == 0 and dy == 1:
            return Wall.NORTH
        elif dx == 0 and dy == -1:
            return Wall.SOUTH
        elif dx == 1 and dy == 0:
            return Wall.EAST
        elif dx == -1 and dy == 0:
            return Wall.WEST
        return Wall.NORTH  # Default case, should not happen if used correctly

    @staticmethod
    def get_opposite_direction(direction: Wall) -> Wall:
        """
        Get the opposite direction of the given direction.
        Args:
            direction (Wall): The direction for which to get the opposite.
        Returns:
            Wall: The opposite direction of the given direction.
        """
        if direction == Wall.NORTH:
            return Wall.SOUTH
        elif direction == Wall.SOUTH:
            return Wall.NORTH
        elif direction == Wall.EAST:
            return Wall.WEST
        elif direction == Wall.WEST:
            return Wall.EAST

    @staticmethod
    def get_direction_as_string(direction: Wall) -> str:
        """
        Get the string representation of a given direction.
        Args:
            direction (Wall): The direction for which to get the string
            representation.
        Returns:
            str: The string representation of the given direction.
        """
        if direction == Wall.NORTH:
            return "NORTH"
        elif direction == Wall.SOUTH:
            return "SOUTH"
        elif direction == Wall.EAST:
            return "EAST"
        elif direction == Wall.WEST:
            return "WEST"
