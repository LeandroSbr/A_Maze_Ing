from .maze import Maze
from .cell import Cell


class Logo_Drawer:
    """
    Utility class to draw a "42" logo in
    the maze by locking specific cells.
    """

    LOGO_SIZE = (7, 5)

    @staticmethod
    def draw_logo(maze: Maze, starting_position: tuple[int, int]) -> None:
        """
        Draw a "42" logo in the maze by locking specific cells.
        The logo is drawn
        in the bottom-right corner of the maze,
        starting from the cell at (width-2, 1).
        """

        # Current "Pen" position for drawing the logo,
        # starting at the bottom-right corner
        x, y = starting_position

        # Silently skip if the starting position is outside the maze bounds
        if (x, y) not in maze.cells:
            return

        # Current cell variable used for locking cells while drawing the logo
        cell: Cell

        try:
            # drawing the 4
            for _ in range(2):
                cell = maze.cells[(x, y)]
                cell.node.is_locked = True
                y -= 1
            for _ in range(2):
                cell = maze.cells[(x, y)]
                cell.node.is_locked = True
                x += 1
            for _ in range(3):
                cell = maze.cells[(x, y)]
                cell.node.is_locked = True
                y -= 1

            # drawing the 2
            x, y = starting_position
            x += 4
            for _ in range(2):
                cell = maze.cells[(x, y)]
                cell.node.is_locked = True
                x += 1
            for _ in range(2):
                cell = maze.cells[(x, y)]
                cell.node.is_locked = True
                y -= 1
            for _ in range(2):
                cell = maze.cells[(x, y)]
                cell.node.is_locked = True
                x -= 1
            for _ in range(2):
                cell = maze.cells[(x, y)]
                cell.node.is_locked = True
                y -= 1
            for _ in range(3):
                cell = maze.cells[(x, y)]
                cell.node.is_locked = True
                x += 1
        except KeyError:
            # Logo drawing went out of maze bounds; silently skip.
            pass
