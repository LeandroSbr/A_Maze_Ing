from .color import Color
from .maze_renderer_mlx import MazeRendererMlx
from mazegen.cell import Cell
from mazegen.directions_helper import Wall
from .mlx_color_palette import MlxColorPalette
from .mlx_handler import MlxHandler


class CellRenderMlx:
    """Class respondable to render a single Cell in Mlx renderer.
    Use the MlxColorPalette class for colors
    Use MlxHandler for size and coordinates in Mlx pointer and window"""
    colors: MlxColorPalette
    drawing_settings: MlxHandler
    cell: Cell
    size: int
    maze_renderer: MazeRendererMlx
    window_coords: tuple[int, int]

    def __init__(
        self,
        colors: MlxColorPalette,
        cell: Cell,
        tile_size: int,
        maze_renderer: MazeRendererMlx,
    ) -> None:
        self.colors: MlxColorPalette = colors
        self.cell: Cell = cell
        self.size: int = tile_size
        # Size of the cell on screen
        self.maze_renderer: MazeRendererMlx = maze_renderer
        self.window_coords = self.cell_to_window_space()

    def fill_with_color(self, color: Color) -> None:
        """Method to fill the given window coordinates with pixels
        of the given color"""

        px, py = self.window_coords
        for y in range(py, py + self.size):
            for x in range(px, px + self.size):
                self.maze_renderer.draw_pixel((x, y), color)

    def cell_to_window_space(self) -> tuple[int, int]:
        """Method to get cell coordinates in window"""

        maze_height = self.maze_renderer.maze.configs.height
        row_from_top = maze_height - 1 - self.cell.node.y
        return self.cell.node.x * self.size, row_from_top * self.size

    def draw_content(self) -> None:
        """Check the flags inside the Node class
        to decide the color of the Cell"""

        if self.cell.node.is_locked:
            self.fill_with_color(self.colors.logo)
        if self.cell.node.is_entry:
            self.fill_with_color(self.colors.entrance)
        if self.cell.node.is_exit:
            self.fill_with_color(self.colors.exit)
        # if self.cell.node.bfs_visited:
        #     self.fill_with_color(self.colors.bfs_visited)
        if self.cell.node.is_path:
            self.fill_with_color(self.colors.path)

    def draw_walls(self) -> None:
        """Check if the walls in given direction is close.
        If it's close it draw it """

        px, py = self.window_coords
        size = self.size
        walls = self.cell.walls
        wall_color = self.colors.wall

        if Wall.NORTH in walls:
            for x in range(px, px + size):
                self.maze_renderer.draw_pixel((x, py), wall_color)
        if Wall.SOUTH in walls:
            for x in range(px, px + size):
                self.maze_renderer.draw_pixel((x, py + size - 1), wall_color)
        if Wall.WEST in walls:
            for y in range(py, py + size):
                self.maze_renderer.draw_pixel((px, y), wall_color)
        if Wall.EAST in walls:
            for y in range(py, py + size):
                self.maze_renderer.draw_pixel((px + size - 1, y), wall_color)

    def render(self) -> None:
        """Main cell render method"""

        self.draw_content()
        self.draw_walls()
