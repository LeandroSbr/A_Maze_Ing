from .ui_button import UIButton
from .mlx_color_palette import MlxColorPalette
from mazegen.maze import Maze
from mazegen.cell import Cell
from .color_presets import ColorPresets
from .mlx_handler import MlxHandler
from .color import Color
from typing import Any, Callable
import time

Coords = tuple[int, int]


class MazeRendererMlx:
    """Class responsable to render a visual representation of the maze
    using Mlx library"""

    maze: Maze
    current_palette: MlxColorPalette
    mlx: MlxHandler
    current_color: Color
    window: Any  # mlx _NamedFuncPointer
    window_title: str = "A-Maze-ing"
    background: Any  # mlx _NamedFuncPointer

    def __init__(self, maze: Maze) -> None:
        self.maze: Maze = maze
        self.default_palette: MlxColorPalette = MlxColorPalette()
        self.alt_palette: MlxColorPalette = MlxColorPalette(
            wall=ColorPresets.RED.value,
            background=ColorPresets.LIGHT_BLUE.value,
            entrance=ColorPresets.WHITE.value,
            exit=ColorPresets.BLACK.value,
            logo=ColorPresets.GREEN.value,
            bfs_visited=ColorPresets.YELLOW.value,
            path=ColorPresets.ORANGE.value,
        )
        self.current_palette = self.default_palette
        # Two different palettes to manage the switch color operation

        self.initialize_mlx()

        self.wire_up_events()

        self.animating: bool = False
        self.path_progress: int = 0
        self.path: list[Cell] = []

        self.animation_delay: float = 0.001
        self.last_frame_time: float = 0

    def switch_colors(self) -> None:
        """Method to switch the color palettes"""
        if self.current_palette == self.default_palette:
            self.current_palette = self.alt_palette
        else:
            self.current_palette = self.default_palette

    def initialize_buttons(self) -> None:
        """Method to inizialize the buttons attributes"""
        self.buttons: list[UIButton] = []
        self.buttons_amount: int = 5
        self.button_width: int = 80
        self.button_height: int = 25
        self.spacing: float = 3

    def wire_up_events(self) -> None:
        """Methods that register the events to catch during the loop"""
        self.mlx.mlx.mlx_key_hook(  # pyright: ignore[reportUnknownMemberType]
            self.window, self.try_to_quit, self.mlx.pointer
        )
        self.mlx.mlx.mlx_key_hook(  # pyright: ignore[reportUnknownMemberType]
            self.window, self.try_to_show_path, self.mlx.pointer
        )
        # 33 is the event code for the window close button (X)
        # 0 is the mask for no modifiers
        self.mlx.mlx.mlx_hook(  # pyright: ignore[reportUnknownMemberType]
            self.window, 33, 0, self.close_window, self.mlx.pointer
        )
        # 4 is the event code for mouse button press
        # 1 << 2 is the mask for left mouse button
        self.mlx.mlx.mlx_hook(  # pyright: ignore[reportUnknownMemberType]
            self.window, 4, 1 << 2, self.on_mouse_click, self.mlx.pointer
        )

        self.mlx.mlx.mlx_loop_hook(  # pyright: ignore[reportUnknownMemberType]
            self.mlx.pointer, self.update, self.mlx.pointer
        )

    def initialize_mlx(self) -> None:
        """Method that inizialize Mlx from MlxHandler class
        and setup and create the window and the image"""

        self.mlx = MlxHandler()

        if not self.mlx.pointer:
            raise RuntimeError("Error initializing MLX")

        self.setup_window()
        self.initialize_buttons()
        self.setup_buttons_rect()
        self.window = self.mlx.create_window(self.windows_size,
                                             self.window_title)
        self.background = self.mlx.create_image(self.windows_size)

    def setup(
        self,
        regen_action: Callable[[], None],
        toggle_path_action: Callable[[], None],
        switch_color_action: Callable[[], None],
        switch_renderer: Callable[[], None],
        quit_action: Callable[[], None],
    ) -> None:
        """Method to register the Callable objects for buttons events
        and to create the button objects"""

        self.register_UI_callbacks(
            regen_action, toggle_path_action, switch_color_action,
            switch_renderer, quit_action
        )
        self.create_buttons()

    def setup_window(self) -> None:
        """Method to setep the window size and the UI section size"""

        self.UI_size = max(80, int(self.maze.configs.height))
        self.windows_width = self.maze.configs.width * self.mlx.tile_size
        self.windows_height = self.maze.configs.height * self.mlx.tile_size
        self.windows_size: tuple[int, int] = (
            self.windows_width,
            self.windows_height + self.UI_size,
        )

    def setup_buttons_rect(self) -> None:
        """Method to setup the composition, position and spacing
        for the buttons"""

        buttons_width = int(self.buttons_amount * self.button_width)
        spacing_width = int((self.buttons_amount - 1) * self.spacing)
        total_button_spacing = buttons_width + spacing_width

        self.button_rect_x = (self.windows_width - total_button_spacing) // 2
        self.button_rect_y = self.windows_height + (
            self.UI_size // 2 - self.button_height // 2
        )

    def create_buttons(self) -> None:
        """Method that create the buttons"""

        self.buttons_data: tuple[tuple[str, Callable[[], None]], ...] = (
            ("Regen", self.regen_action),
            ("Path", self.toggle_path_action),
            ("Color", self.switch_color_action),
            ("Switch", self.switch_renderer),
            ("Quit", self.quit_action),
        )
        for i in range(self.buttons_amount):

            button_x = (int)(
                self.button_rect_x + i * (self.button_width + self.spacing)
            )
            btn = UIButton(
                self.mlx,
                self.window,
                self.buttons_data[i][0],
                (button_x, self.button_rect_y),
                self.buttons_data[i][1],
            )
            self.buttons.append(btn)

    def load_buttons(self) -> None:
        """Method that put each button on the window"""

        for button in self.buttons:
            button.draw()

    def draw_pixel(self, coords: Coords, color: Color) -> None:
        """Modify color of the pixel in given coordinates"""

        x, y = coords
        if 0 <= x < self.windows_width and 0 <= y < self.windows_height:
            offset = y * self.mlx.line_size + x * self.mlx.bytes_pp
            self.mlx.raw_bytes[offset + 0] = color.b
            self.mlx.raw_bytes[offset + 1] = color.g
            self.mlx.raw_bytes[offset + 2] = color.r
            self.mlx.raw_bytes[offset + 3] = color.a

    def clear_screen(self) -> None:
        """Make all the window of the bg_color"""

        for y in range(self.windows_height):
            for x in range(self.windows_width):
                self.draw_pixel((x, y), self.current_palette.background)

    def draw_maze(self) -> None:
        """Function to color pixels of all the image"""
        # Late import to resolve circular dependency between MazeRendererMlx
        # and CellRenderMlx
        from .cell_renderer_mlx import CellRenderMlx

        for cell in self.maze.cells.values():
            cell_renderer = CellRenderMlx(
                self.current_palette, cell, self.mlx.tile_size, self
            )
            cell_renderer.render()

        self.mlx.update_window(self.window, self.background)

    def render(self) -> None:
        """Main render logic"""
        self.clear_screen()
        self.draw_maze()
        self.load_buttons()
        self.mlx.update_window(self.window, self.background)

    def try_to_quit(self, keycode: int, param: Any) -> None:
        """ESC trigger event checker"""
        # ESC code
        if keycode == 65307:
            self.close_window(param)

    def try_to_show_path(self, keycode: int, _: Any) -> None:
        """Path animation event trigger checher"""
        # Spacebar code
        if keycode == 32:
            if self.path:
                self.animating = True
                self.last_frame_time = time.time()

    def on_mouse_click(self, _: int, x: int, y: int, __: Any) -> None:
        """Button click event checher"""
        for btn in self.buttons:
            btn.handle_click(x, y)

    def close_window(self, param: Any) -> int:
        """Close event handler when clicking the window close button (X)."""
        self.mlx.mlx.mlx_loop_exit(param)
        # pyright: ignore[reportUnknownMemberType]
        return 0

    def force_close_window(self) -> None:
        """Force close the window and exit the program."""
        self.mlx.mlx.mlx_loop_exit(self.mlx.pointer)

    def execute_switch(self) -> None:
        """Method to close the current Mlx render and
        prepare to switch to Ascii render"""
        # Deprecated in favor of force_close_window used from the
        # higher-level controller. Kept for backward compatibility.
        self.mlx.mlx.mlx_loop_exit(self.mlx.pointer)

    def update(self, _: Any) -> None:
        """Method that create a loop and animate each cell at a time
        to show the path to exit"""

        if self.animating:
            current_time = time.time()
            if current_time - self.last_frame_time >= self.animation_delay:
                self.last_frame_time = current_time
                if self.path_progress < len(self.path):
                    cell = self.path[self.path_progress]
                    cell.node.is_path = True
                    cell.node.is_animated = True

                    # Draw only the updated cell instead of redrawing
                    # the whole maze to speed up the animation.
                    from .cell_renderer_mlx import CellRenderMlx

                    cell_renderer = CellRenderMlx(
                        self.current_palette,
                        cell,
                        self.mlx.tile_size,
                        self,
                    )
                    cell_renderer.render()
                    self.mlx.update_window(self.window, self.background)

                    self.path_progress += 1
                else:
                    self.animating = False

    def start_animation(self, path: list[Cell]) -> None:
        """Setup for the start of path animation"""
        print("Entrato")
        self.path = path
        self.path_progress = 0

    def start_loop(self) -> None:
        """Main loop of Mlx window"""

        self.render()
        self.mlx.mlx.mlx_loop(  # pyright: ignore[reportUnknownMemberType]
            self.mlx.pointer
        )  # pyright: ignore[reportUnknownMemberType]
        # After the MLX loop exits (via quit or renderer switch),
        # clean up the MLX resources once.
        self.mlx.cleanup(self.window, self.background)

    def register_UI_callbacks(
        self,
        regen_action: Callable[[], None],
        toggle_path_action: Callable[[], None],
        switch_color_action: Callable[[], None],
        switch_renderer: Callable[[], None],
        quit_action: Callable[[], None],
    ) -> None:
        """Registartion of triggers callback for buttons"""

        self.regen_action = regen_action
        self.toggle_path_action = toggle_path_action
        self.switch_color_action = switch_color_action
        self.switch_renderer = switch_renderer
        self.quit_action = quit_action
