from .ascii.maze_renderer_terminal import MazeRendererTerminal

try:
    from .mlx.maze_renderer_mlx import MazeRendererMlx
    from .mlx.mlx_color_palette import MlxColorPalette
except ImportError:
    pass

__all__ = ["MazeRendererTerminal", "MazeRendererMlx", "MlxColorPalette"]
