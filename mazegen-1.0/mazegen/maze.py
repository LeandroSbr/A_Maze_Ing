from .configs import Configs
from .cell import Cell
from typing import Dict, Tuple
from .node import Node
from .path import Path


class Maze:
    """Represents the maze structure, including its dimensions, entry and
    exit points, and the cells that make up the maze."""

    configs: Configs
    """The configuration parameters for the maze, including dimensions,
    entry/exit points, and other"""
    path: Path

    def __init__(
        self,
        configs: Configs,
        cells: Dict[Tuple[int, int], Cell] | None = None,
    ):
        self.configs = configs
        self.cells = cells if cells is not None else {}
        # Initialize the cells dictionary with Cell objects
        # for each coordinate in the maze.
        for y in range(self.configs.height):
            for x in range(self.configs.width):
                self.cells[(x, y)] = Cell(Node(x, y))
                cell: Cell = self.cells[(x, y)]
                if (cell.node.x, cell.node.y) == configs.entry:
                    cell.node.is_entry = True
                elif (cell.node.x, cell.node.y) == configs.exit:
                    cell.node.is_exit = True

    @classmethod
    def from_configs(cls, configs: Configs) -> "Maze":
        """Create a Maze instance from the provided configurations."""
        return cls(configs=configs)

    def as_printable_string(self) -> str:
        """Generate a string representation of the maze with special tokens
        for locked cells and optional coloring for the logo."""
        lines: list[str] = []
        # The maze is printed from top to bottom, so we iterate over the
        # y-coordinates in reverse order.
        for y in range(self.configs.height - 1, -1, -1):
            row = ""
            for x in range(self.configs.width):
                if self.cells[(x, y)].node.is_locked:
                    token = (
                        self.configs.logo_special_token
                        if self.configs.logo_special_token
                        else "F"
                    )
                    row += f"\033[{self.configs.logo_color}m{token}\033[39m"
                else:
                    row += format(self.cells[(x, y)].to_hex_value(), "X")
            lines.append(row)
        return "\n".join(lines)

    # The __str__ method provides a string representation of the maze,
    # where each cell is represented by a hexadecimal value corresponding to
    # its walls,
    def __str__(self) -> str:
        lines: list[str] = []
        # The maze is printed from top to bottom, so we iterate over the
        # y-coordinates in reverse order.
        for y in range(self.configs.height - 1, -1, -1):
            row = ""
            for x in range(self.configs.width):
                row += format(self.cells[(x, y)].to_hex_value(), "X")
            lines.append(row)
        return "\n".join(lines)
