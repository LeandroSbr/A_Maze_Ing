import sys
import os
from parser import Parser
from rendering.ascii.maze_renderer_terminal import MazeRendererTerminal
from sys import argv
from mazegen.maze_generator import MazeGenerator
from rendering.mlx.maze_renderer_mlx import MazeRendererMlx
from mazegen.pathfinder import Pathfinder
from mazegen.path import Path
from errors_printer import ErrorsPrinter
from typing import List, Any


class AMazeIng:
    """Main class for the A Maze Ing maze generation and
    visualization application.

    This class orchestrates maze generation, pathfinding, and rendering in both
    ASCII terminal and MLX graphical modes. It handles user interactions for
    regenerating mazes, toggling paths, switching renderers,
    and rotating colors.
    """

    def __init__(self, configs_file: str) -> None:
        """Instantiate Parser and Generator.
        Parsing of the given data from .txt file.
        Generate the maze.

        Args:
            str name of the .txt file with the data for build the maze"""

        self.parser = Parser()
        self.maze_generator = MazeGenerator()
        self.configs = self.parser.parse_configs(configs_file)
        self.generate_maze(self.configs.seed)
        pass

    def save_results(self) -> None:
        """Write in the result.txt file the maze configuration in hex values.
        Write also Entry point, exit point, seed used
        and the path from entry to exit using 'NESW' format as string"""

        raw_string_maze = self.maze.__str__()
        file_data: str = (
            f"{raw_string_maze}\n\nEntry: {self.configs.entry}\n"
            f"Exit: {self.configs.exit}\n"
            f"Seed: {self.configs.seed}\n"
            f"Path: {self.maze.path.as_printable_string()}\n"
        )
        with open(self.configs.output_file, "w") as f:
            f.write(file_data)

    def generate_maze(self, custom_seed: int = 0) -> None:
        """Generate and resolve a maze using a given seed data.
        Save the data in result.txt file

        Args:
            integer to indicate the new seed of the maze"""

        self.configs.seed = custom_seed
        self.maze = self.maze_generator.create_maze(self.configs)
        self.maze.path = Path(Pathfinder.a_star_pathfinding(self.maze))
        self.save_results()

    def main(self) -> None:
        """Split the use of Ascii render and Mlx render"""

        if self.configs.use_ascii:
            self.ascii_loop()
        else:
            self.mlx_loop()

    def ascii_loop(self) -> None:
        """Execute Ascii render with his UI."""

        self.generate_maze(self.configs.seed)
        self.ascii_renderer = MazeRendererTerminal(self.maze, self.configs)
        self.ascii_renderer.generate_render()
        while True:
            print("1 - Regenerate a new Maze")
            print("2 - Show/Hide path to exit")
            print("3 - Rotate Maze colors")
            print("4 - Switch renderer")
            print("5 - Quit")
            choice = input("Choice? (1-5): ")
            match choice:
                case "1":
                    self.generate_maze(self.configs.seed + 1)
                    self.ascii_renderer = MazeRendererTerminal(self.maze,
                                                               self.configs)
                    self.ascii_renderer.generate_render()
                case "2":
                    self.ascii_renderer.toggle_path()
                    self.ascii_renderer.render()
                case "3":
                    self.ascii_renderer.switch_drawing_settings()
                    self.ascii_renderer.render()
                case "4":
                    self.configs.use_ascii = False
                    os.system("clear")
                    self.main()
                case "5":
                    print("Quitting..")
                    break
                case _:
                    print("Select a valid input")

    def mlx_loop(self) -> None:
        """Execute Mlx render with his UI"""

        def regen_action() -> None:
            """Regen a new maze incrementing by 1 the seed"""

            self.generate_maze(self.configs.seed + 1)
            self.mlx_renderer.maze = self.maze
            # Update path used by the MLX animation for the new maze
            self.mlx_renderer.start_animation(self.maze.path.cells)
            self.mlx_renderer.render()

        def toggle_path_action() -> None:
            """Hide or Show path"""

            self.maze.path.toggle_visibility()
            self.mlx_renderer.render()

        def switch_color_action() -> None:
            """Switch the color presets"""

            self.mlx_renderer.switch_colors()
            self.mlx_renderer.render()

        def switch_renderer() -> None:
            """Switch the renderer for the same maze"""
            # Ask MLX loop to exit and mark that we want ASCII next.
            self.configs.use_ascii = True
            self.mlx_renderer.force_close_window()

        def quit_action() -> None:
            """Close the program"""

            print("Quitting..")
            self.mlx_renderer.force_close_window()

        self.mlx_renderer = MazeRendererMlx(self.maze)
        self.mlx_renderer.setup(
            regen_action, toggle_path_action, switch_color_action,
            switch_renderer, quit_action
        )
        self.mlx_renderer.render()
        self.mlx_renderer.start_animation(self.maze.path.cells)
        self.mlx_renderer.start_loop()

        # After MLX loop finishes (either by quit or switch), decide next step.
        if self.configs.use_ascii:
            self.ascii_loop()


def run_test(test_file: str) -> None:
    """Run tests from a configuration file and
    report results for each test case.

    Tests are separated by lines containing exactly '-----'.
    """

    try:
        with open(test_file, "r") as f:
            lines = f.readlines()
    except (FileNotFoundError, PermissionError) as e:
        print(f"Error reading test file: {e}")
        return

    test_cases: List[Any] = []
    current_test: List[str] = []
    start_line = None

    for i, line in enumerate(lines, 1):
        stripped: str = line.strip()

        if stripped == "-----":
            if current_test:
                test_cases.append((current_test, start_line))
                current_test = []
                start_line = None
            continue

        if stripped.startswith("#"):
            continue

        if not current_test:
            start_line = i

        current_test.append(line)

    if current_test:
        test_cases.append((current_test, start_line))

    passed: int = 0
    failed: int = 0

    for idx, (test_lines, start_line) in enumerate(test_cases, 1):
        print(f"\nTest {idx} (line {start_line}):")

        parser: Parser = Parser()

        try:
            pairs = parser._parse_key_values(test_lines)
            parser._validate_mandatory_keys(pairs)
            parser._build_configs(pairs)

            print("  ✓ PASSED")
            passed += 1

        except ValueError as e:
            print(f"  ✗ FAILED: {e}")
            failed += 1

        except Exception as e:
            print(f"  ✗ ERROR: {type(e).__name__}: {e}")
            failed += 1

    print(f"\n{'='*50}")
    print(f"Total: {passed + failed} | Passed: {passed} | Failed: {failed}")
    print(f"{'='*50}")


if __name__ == "__main__":
    if "--test" in argv:
        run_test(argv[2])
        sys.exit(0)
    if len(argv) != 2:
        ErrorsPrinter.print_error(
            "Number of arguments must be 2 (script name + config file path)"
        )
        sys.exit(1)
    amazing = AMazeIng(argv[1])
    amazing.main()
