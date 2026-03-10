from pathlib import Path

from .mlx_handler import MlxHandler
from typing import Any, Callable


class UIButton:
    """Class to create and setup button object for Mlx rendering"""

    ROOT_DIR = Path(__file__).parent.parent.parent.parent
    BUTTONS_DIR = ROOT_DIR / "Assets" / "Graphics" / "Sprites" / "Buttons"
    """Directory for Buttons png file"""

    def __init__(
        self,
        mlx_handler: MlxHandler,
        window: Any,
        image_name: str,
        position: tuple[int, int],
        callback: Callable[[], None],
    ) -> None:
        self.mlx = mlx_handler
        self.window = window
        self.callback = callback
        self.width: int
        self.height: int
        self.img, self.width, self.height = (
            self.mlx.mlx.mlx_png_file_to_image(
                # pyright: ignore[reportUnknownMemberType]
                self.mlx.pointer, str(self.BUTTONS_DIR / f"{image_name}.png")
            )
        )
        # Load the png file in the image data, returning the img, the width
        # and the height

        if not self.img:
            raise RuntimeError(
                f"Failed to load {self.BUTTONS_DIR / f'{image_name}.png'}"
            )
        self.x = position[0]
        self.y = position[1]

    def draw(self) -> None:
        """Put the button img in the window"""

        self.mlx.mlx.mlx_put_image_to_window(
            # pyright: ignore[reportUnknownMemberType]
            self.mlx.pointer, self.window, self.img, self.x, self.y
        )

    def is_clicked(self, mouse_x: int, mouse_y: int) -> bool:
        """Bool to check if the mouse click event happend
        inside button coordinates"""

        return (
            self.x <= mouse_x <= self.x + self.width
            and self.y <= mouse_y <= self.y + self.height
        )

    def handle_click(self, mouse_x: int, mouse_y: int) -> None:
        """Button callback functions recall"""

        if self.is_clicked(mouse_x, mouse_y):
            self.callback()
