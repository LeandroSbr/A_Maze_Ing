from .color import Color
from dataclasses import dataclass, field
from .color_presets import ColorPresets


@dataclass
class MlxColorPalette:
    """Dataclass that setup palette for Mlx render"""

    wall: Color = field(default_factory=lambda: ColorPresets.BLACK.value)
    background: Color = field(default_factory=lambda: ColorPresets.WHITE.value)
    entrance: Color = field(default_factory=lambda: ColorPresets.GREEN.value)
    exit: Color = field(default_factory=lambda: ColorPresets.RED.value)
    logo: Color = field(default_factory=lambda: ColorPresets.YELLOW.value)
    bfs_visited: Color = field(default_factory=lambda: ColorPresets.ORANGE.
                               value)
    path: Color = field(default_factory=lambda: ColorPresets.LIGHT_BLUE.value)
