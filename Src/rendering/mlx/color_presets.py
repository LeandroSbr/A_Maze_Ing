from enum import Enum

from .color import Color


class ColorPresets(Enum):
    """Enum for color presets using Color class, for Mlx"""

    WHITE = Color(255, 255, 255, 255)
    BLACK = Color(0, 0, 0, 255)
    GREEN = Color(0, 255, 0, 255)
    RED = Color(255, 0, 0, 255)
    YELLOW = Color(255, 255, 0, 255)
    ORANGE = Color(255, 165, 0, 255)
    LIGHT_BLUE = Color(173, 216, 230, 255)
