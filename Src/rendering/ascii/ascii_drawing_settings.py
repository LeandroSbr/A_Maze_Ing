from dataclasses import dataclass, field
from .ascii_symbol import AsciiSymbol


@dataclass
class AsciiPalette:
    """Dataclass for Ascii color palette"""

    entrance_symbol: AsciiSymbol = field(
        default_factory=lambda: AsciiSymbol(character="E", color_code=32)
    )
    exit_symbol: AsciiSymbol = field(
        default_factory=lambda: AsciiSymbol(character="X", color_code=31)
    )
    path_symbol: AsciiSymbol = field(
        default_factory=lambda: AsciiSymbol(character="0", color_code=36)
    )
    bfs_visited_symbol: AsciiSymbol = field(
        default_factory=lambda: AsciiSymbol(character=" ", color_code=0)
    )
    logo_symbol: AsciiSymbol = field(
        default_factory=lambda: AsciiSymbol(character="@", color_code=33)
    )
    current_symbol: AsciiSymbol = field(
        default_factory=lambda: AsciiSymbol(character="*", color_code=0)
    )
    empty_symbol: AsciiSymbol = field(
        default_factory=lambda: AsciiSymbol(character=" ", color_code=0)
    )
    corner_symbol: AsciiSymbol = field(
        default_factory=lambda: AsciiSymbol(character="+", color_code=0)
    )
    horizontal_wall_symbol: AsciiSymbol = field(
        default_factory=lambda: AsciiSymbol(character="---", color_code=0)
    )
    vertical_wall_symbol: AsciiSymbol = field(
        default_factory=lambda: AsciiSymbol(character="|", color_code=0)
    )

    def get_NS_wall_symbol(self, is_wall_closed: bool) -> str:
        """Method that return the string based on the wall status"""
        wall_width = len(self.horizontal_wall_symbol.character)
        if is_wall_closed:
            result = self.corner_symbol.as_string()
            result += self.horizontal_wall_symbol.as_string()
            return result
        result = self.corner_symbol.as_string()
        result += " " * wall_width
        return result

    def adapt_to_terminal_width(self, width: int) -> None:
        """
        Adapt the wall symbols to fit the terminal width by adjusting
        the number of characters used for the horizontal wall symbol.
        This method calculates the appropriate width for the horizontal
        wall symbol based on the maze dimensions and the terminal width,
        ensuring that the maze is displayed correctly without
        exceeding the terminal width.
        Args:
            width (int): The width of the terminal in characters,
            which is used to determine how to adapt the wall symbols.
        """
        self.horizontal_wall_symbol.adapt_to_terminal_width(width)
        self.empty_symbol.adapt_to_terminal_width(width)
        self.path_symbol.adapt_to_terminal_width(width)
        self.bfs_visited_symbol.adapt_to_terminal_width(width)
        self.entrance_symbol.adapt_to_terminal_width(width)
        self.exit_symbol.adapt_to_terminal_width(width)
        self.logo_symbol.adapt_to_terminal_width(width)
