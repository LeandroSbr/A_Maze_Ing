from .ascii_drawing_settings import AsciiPalette
from mazegen.maze import Maze
from mazegen.directions_helper import Wall
from .cell_renderer_terminal import AsciiCellRenderer
from mazegen.configs import Configs
import os
import shutil
import time


class MazeRendererTerminal:
    """Class responsable to render the maze after DFS algorithm"""

    def __init__(self, maze: Maze, configs: Configs) -> None:
        self.maze = maze
        self.configs = configs
        self.main_palette = AsciiPalette()
        self.current_palette = self.main_palette

        self.alt_palette = AsciiPalette()
        self.alt_palette.entrance_symbol.change_color(34)
        self.alt_palette.exit_symbol.change_color(32)
        self.alt_palette.path_symbol.change_color(33)
        self.alt_palette.logo_symbol.change_color(31)
        self.alt_palette.corner_symbol.change_color(36)
        self.alt_palette.vertical_wall_symbol.change_color(36)
        self.alt_palette.horizontal_wall_symbol.change_color(36)
        # Two palette to manage switch color action

        if configs.logo_special_token != "":
            new_character = f"{configs.logo_special_token}"
            self.main_palette.logo_symbol.change_character(new_character)
            self.alt_palette.logo_symbol.change_character(new_character)
        self.adapt_symbols_to_terminal_width()
        self.show = True

    def switch_drawing_settings(self) -> None:
        """
        Switch between the main and alternative color palettes
        for rendering the maze.
        This method toggles the current palette used for rendering and adapts
        the symbols to fit the terminal width accordingly.
        It allows for dynamic changes in the visual representation of the
        maze, such as changing colors or symbols, without needing to modify
        the underlying maze structure.
        """
        if self.current_palette == self.main_palette:
            self.current_palette = self.alt_palette
        else:
            self.current_palette = self.main_palette
        self.adapt_symbols_to_terminal_width()

    def adapt_symbols_to_terminal_width(self) -> None:
        """
        Adapt the wall symbols to fit the terminal width by adjusting
        the number of characters used for the horizontal wall symbol.
        This method calculates the appropriate width for the horizontal wall
        symbol based on the maze dimensions and the terminal width,
        ensuring that the maze is displayed correctly without exceeding
        the terminal width.
        """
        terminal_width = shutil.get_terminal_size(fallback=(120, 24)).columns
        maze_width = self.maze.configs.width

        selected_inner_width = 1
        for candidate in (3, 2, 1):
            required_width = maze_width * (candidate + 1) + 1
            if required_width <= terminal_width:
                selected_inner_width = candidate
                break
        self.main_palette.adapt_to_terminal_width(selected_inner_width)
        self.alt_palette.adapt_to_terminal_width(selected_inner_width)

    def build_horizontal_border(self, y: int, direction: Wall) -> str:
        """
        Build up and bottom line of horizonal walls (+---+)
        Args:
            y (int): The Y coordinate of the line to build, which determines
            which cells to check for wall status.
            direction (Wall): The direction of the wall to check
            (either Wall.NORTH or Wall.SOUTH), which is used to determine how
            to render the horizontal border based on the presence of walls
            in that direction.
        Returns:
            str: A string representing the horizontal border line,
            constructed based on the wall status of the
        """
        line = ""
        width = self.maze.configs.width
        for x in range(width):
            cell = self.maze.cells[(x, y)]
            renderer = AsciiCellRenderer(cell, self.current_palette)
            line += renderer.render_NS_walls(direction)
        line += self.current_palette.corner_symbol.as_string()
        return line

    def build_middle_line(self, y: int) -> str:
        """Built middle line with vertical walls and content
        Args:
            y (int): The Y coordinate of the line to build, which determines
            which cells to check for wall status and content rendering.
        Returns:
            str: A string representing the middle line, constructed based on
            the wall status and content of the cells.
        """
        line = ""
        width = self.maze.configs.width
        for x in range(width):
            cell = self.maze.cells[(x, y)]
            renderer = AsciiCellRenderer(cell, self.current_palette)
            if x == 0:
                line += self.current_palette.vertical_wall_symbol.as_string()
            line += renderer.render_content()
            if x == width - 1:
                line += self.current_palette.vertical_wall_symbol.as_string()
            else:
                right_neighbor = self.maze.cells[(x + 1, y)]
                separator_closed = cell.is_wall_closed(
                    Wall.EAST
                ) or right_neighbor.is_wall_closed(Wall.WEST)
                line += (
                    self.current_palette.vertical_wall_symbol.as_string()
                    if separator_closed
                    else " "
                )
        return line

    def render(self) -> None:
        """Print maze on terminal.
        Reverse Y coordinates to be consistent with cartesian coordinates"""
        height = self.configs.height

        os.system("clear")
        for y in reversed(range(height)):
            print(self.build_horizontal_border(y, Wall.NORTH))
            print(self.build_middle_line(y))

        print(self.build_horizontal_border(0, Wall.SOUTH))

    def show_path(self) -> None:
        """
        Show the path by setting the is_path attribute of each cell in the
        path to True, which can be used for visualization purposes.
        This method iterates through each cell in the maze path, marks it
        as part of the path, and renders the maze after each update to create
        an animation effect of the path being revealed step by step.
        """
        for cell in self.maze.path.cells:
            cell.node.is_animated = True
            cell.node.is_path = True
            os.system("clear")
            self.render()
            time.sleep(0.1)
        self.maze.path.is_visible = True

    def generate_render(self) -> None:
        """
        Generate the maze and render it on the terminal. This method first
        renders the maze structure using the current palette settings,
        and then calls the show_path method to reveal the path through
        the maze with an animation effect.
        """
        self.render()
        self.show_path()

    def toggle_path(self) -> None:
        """
        Toggle the visibility of the path by setting the is_path attribute of
        each cell in the path to the value of show. This method checks
        the current visibility state of the path and either shows or
        hides it accordingly, allowing for dynamic visualization of the path
        through the maze without needing to regenerate the maze structure.
        """
        self.maze.path.toggle_visibility()
        self.show = not self.show
