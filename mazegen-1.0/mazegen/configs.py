from dataclasses import dataclass

LOGO_SIZE: tuple[int, int] = (7, 5)
"""Width and height (in cells) of the "24" logo drawn inside the maze."""
MAZE_MIN_SIZE: tuple[int, int] = (9, 7)
"""Minimum allowed maze dimensions (width, height)."""
MAZE_MAX_SIZE: tuple[int, int] = (45, 23)
"""Maximum allowed maze dimensions for optimal render (width, height)"""


@dataclass
class Configs:

    width: int
    height: int
    entry: tuple[int, int]
    exit: tuple[int, int]
    output_file: str
    is_perfect: bool
    seed: int
    logo_special_token: str
    logo_start_point: tuple[int, int]
    logo_color: int
    use_ascii: bool

    def __post_init__(self) -> None:
        """Validate all fields immediately after construction."""
        self._validate_maze_dimensions()
        self._validate_entry_exit()
        self._validate_logo_position()
        self._validate_entry_exit_not_on_logo()

    def _validate_maze_dimensions(self) -> None:
        """Validate that the maze dimensions are within the allowed range."""
        if self.width < MAZE_MIN_SIZE[0] or self.height < MAZE_MIN_SIZE[1]:
            raise ValueError(
                "Maze dimensions must be at least "
                f"{MAZE_MIN_SIZE[0]}x{MAZE_MIN_SIZE[1]}, "
                f"got {self.width}x{self.height}"
            )
        if self.width > MAZE_MAX_SIZE[0] or self.height > MAZE_MAX_SIZE[1]:
            raise ValueError(
                "Maze dimensions must be at most "
                f"{MAZE_MAX_SIZE[0]}x{MAZE_MAX_SIZE[1]}, "
                f"got {self.width}x{self.height}"
            )

    def _validate_logo_position(self) -> None:
        """Validate that the logo starting position is within the
        allowed area."""
        x, y = self.logo_start_point
        min_x, max_x = 1, self.width - LOGO_SIZE[0] - 1
        min_y, max_y = LOGO_SIZE[1], self.height - 2
        if not (min_x <= x <= max_x):
            raise ValueError(
                f"LOGO_START_POINT_X must be between {min_x} and {max_x}, "
                f"got {x}"
            )
        if not (min_y <= y <= max_y):
            raise ValueError(
                f"LOGO_START_POINT_Y must be between {min_y} and {max_y}, "
                f"got {y}"
            )

    def _validate_entry_exit(self) -> None:
        """
        Validate that the entry and exit points are within the maze bounds
        and not the same.
        """
        if not (
            0 <= self.entry[0] < self.width
            and 0 <= self.entry[1] < self.height
        ):
            raise ValueError(
                f"ENTRY {self.entry} is outside maze bounds "
                f"({self.width}x{self.height})"
            )
        if not (
            0 <= self.exit[0] < self.width
            and 0 <= self.exit[1] < self.height
        ):
            raise ValueError(
                f"EXIT {self.exit} is outside maze bounds "
                f"({self.width}x{self.height})"
            )
        if self.entry == self.exit:
            raise ValueError("ENTRY and EXIT cannot be the same cell")

    def _get_logo_area_cells(self) -> set[tuple[int, int]]:
        """
        Get the set of cell coordinates that are occupied by the logo, based on
        the logo starting position and size.
        Returns:
            set[tuple[int, int]]: A set of (x, y) coordinates for cells
            occupied by the logo.
        """
        x, y = self.logo_start_point
        return {
            (cell_x, cell_y)
            for cell_x in range(x, x + LOGO_SIZE[0])
            for cell_y in range(y - LOGO_SIZE[1] + 1, y + 1)
        }

    def _validate_entry_exit_not_on_logo(self) -> None:
        """
        Validate that the entry and exit points are not located within the logo
        area. This is done by calculating the set of cells occupied by the logo
        """
        logo_area = self._get_logo_area_cells()
        if self.entry in logo_area:
            raise ValueError(f"ENTRY {self.entry} cannot be "
                             "inside the logo area")
        if self.exit in logo_area:
            raise ValueError(f"EXIT {self.exit} cannot be "
                             "inside the logo area")
