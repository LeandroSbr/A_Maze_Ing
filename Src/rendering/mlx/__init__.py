try:
    from .maze_renderer_mlx import MazeRendererMlx
    from .mlx_color_palette import MlxColorPalette
    from .color import Color
    from .mlx_handler import MlxHandler

    __all__ = ["MazeRendererMlx", "MlxColorPalette", "Color", "MlxHandler"]
except ImportError:
    pass
