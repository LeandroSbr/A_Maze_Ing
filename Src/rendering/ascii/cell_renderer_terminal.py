from mazegen.cell import Cell
from mazegen.directions_helper import Wall
from .ascii_drawing_settings import AsciiPalette


class AsciiCellRenderer:
    """Class to render each Cell individually in Ascii rendering"""

    def __init__(self, cell: Cell, drawing_settings: AsciiPalette) -> None:
        self.cell = cell
        self.settings = drawing_settings

    def render_NS_walls(self, direction: Wall) -> str:
        """Return the strings for north and south walls"""
        is_wall_closed = self.cell.is_wall_closed(direction)
        return self.settings.get_NS_wall_symbol(is_wall_closed)

    def render_content(self) -> str:
        """Build center content of the cell"""
        return self.render_center()

    def render_west_wall(self) -> str:
        """Return the strings for west wall"""
        return (
            self.settings.vertical_wall_symbol.as_string()
            if self.cell.is_wall_closed(Wall.WEST)
            else " "
        )

    def render_east_wall(self) -> str:
        """Return the strings for east wall"""
        return (
            self.settings.vertical_wall_symbol.as_string()
            if self.cell.is_wall_closed(Wall.EAST)
            else " "
        )

    def render_center(self) -> str:
        """Build content of the cell"""
        if self.cell.node.is_entry:
            return self.settings.entrance_symbol.as_string()
        elif self.cell.node.is_exit:
            return self.settings.exit_symbol.as_string()
        elif self.cell.node.is_locked:
            return self.settings.logo_symbol.as_string()
        elif self.cell.node.bfs_visited:
            return self.settings.bfs_visited_symbol.as_string()
        elif self.cell.node.is_path:
            return self.settings.path_symbol.as_string()
        else:
            return self.settings.empty_symbol.as_string()
