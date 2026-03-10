from typing import Any
from mlx import Mlx


class MlxHandler:
    """Mlx library setup with tile_size information and
    data for bytes and image changes"""

    tile_size: int = 40
    """size of a single tile"""

    mlx: Mlx
    pointer: int
    """Reference to Mlx library"""

    raw_bytes: Any
    """Drawing settings for an image in memory,
    obtained from mlx_get_data_addr."""
    bpp: int
    """Bits per pixel"""
    line_size: int
    """Size of a line in bytes"""
    fmt: Any
    """Image format, as returned by mlx_get_data_addr"""
    bytes_pp: int
    """Bytes per pixel, calculated as bpp // 8"""

    window_size: tuple[int, int]

    def __init__(self) -> None:
        self.mlx = Mlx()
        self.pointer = self.mlx.mlx_init()

    def setup_from_image(self, mlx: Any, image: Any) -> "MlxHandler":
        """Take the data to modify the image bytes from the image"""

        self.raw_bytes, self.bpp, self.line_size, self.fmt = \
            mlx.mlx_get_data_addr(
                image
            )
        self.bytes_pp = self.bpp // 8
        return self

    def create_window(self, window_size: tuple[int, int], title: str) -> Any:
        """Create the window from the window_size"""

        self.window_size = window_size
        window = self.mlx.mlx_new_window(
            # pyright: ignore[reportUnknownMemberType]
            self.pointer, window_size[0], window_size[1], title
        )
        return window

    def create_image(self, image_size: tuple[int, int]) -> Any:
        """Create the image based on image_size"""

        image = self.mlx.mlx_new_image(
            # pyright: ignore[reportUnknownMemberType]
            self.pointer, image_size[0], image_size[1]
        )
        self.setup_from_image(self.mlx, image)
        return image

    def cleanup(self, window: Any, image: Any) -> None:
        """Distruction of image and windows and free of mlx pointer"""

        # Destroy image if provided
        if image is not None:
            self.mlx.mlx_destroy_image(self.pointer, image)
            # pyright: ignore[reportUnknownMemberType]

        # Destroy window only if it hasn't already been destroyed elsewhere
        if window is not None:
            self.mlx.mlx_destroy_window(self.pointer, window)
            # pyright: ignore[reportUnknownMemberType]

        # Finally release the MLX context
        self.mlx.mlx_release(self.pointer)
        # pyright: ignore[reportUnknownMemberType]

    def update_window(self, window: Any, image: Any) -> None:
        """Load the image data in the window"""

        self.mlx.mlx_put_image_to_window(
            # pyright: ignore[reportUnknownMemberType]
            self.pointer, window, image, 0, 0
        )

    def update(self) -> None:
        """Create the base loop for mlx rendering"""
        self.mlx.mlx_loop(self.pointer)
        # pyright: ignore[reportUnknownMemberType]
