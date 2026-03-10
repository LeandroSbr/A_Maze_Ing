from .directions_helper import DirectionsHelper
from .cell import Cell


class Path:
    """A class representing a path through a maze, consisting of a sequence of
    cells."""

    cells: list[Cell]
    is_visible: bool = False

    def __init__(self, cells: list[Cell]):
        self.cells = cells

    def as_printable_string(self) -> str:
        """Generate a string representation of the path, where each cell is
        represented by its coordinates."""
        out = ""
        for i in range(len(self.cells) - 1):
            x, y = (
                self.cells[i + 1].node.x - self.cells[i].node.x,
                self.cells[i + 1].node.y - self.cells[i].node.y,
            )
            coor = (x, y)
            direction = DirectionsHelper.get_direction_from_delta(coor)
            direction_string = DirectionsHelper.get_direction_as_string(
                direction)[0]
            out += direction_string
        return out

    def show(self) -> None:
        """
        Show the path by setting the is_path attribute of each cell in the path
        to True, which can be used for visualization purposes.
        """
        for cell in self.cells:
            if cell.node.is_animated:
                cell.node.is_path = True
        self.is_visible = True

    def hide(self) -> None:
        """
        Hide the path by setting the is_path attribute of each cell in the path
        to False, which can be used for visualization purposes.
        """
        for cell in self.cells:
            cell.node.is_path = False
        self.is_visible = False

    def toggle_visibility(self) -> None:
        """Toggle the visibility of the path by setting the is_path attribute
        of each cell in the path to the value of show."""
        if self.is_visible:
            self.hide()
        else:
            self.show()
