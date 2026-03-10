from typing import List
import random
from .maze import Maze
from .cell import Cell
from .configs import Configs
from .logo_drawer import Logo_Drawer
from .wall import Wall
from .directions_helper import DirectionsHelper


class MazeGenerator:
    """Class that Generate the maze using DFS algorithm"""

    def create_maze(self, configs: Configs) -> Maze:
        """
        Create a maze based on the provided configurations.
        This method validates the configurations, initializes the maze,
        draws the logo, and generates the maze paths using a
        depth-first search algorithm.
        Args:
            configs (Configs): The configurations for maze generation,
            including dimensions, entry and exit points, logo position,
            and other settings.
        Returns:
            Maze: The generated maze object based on the provided
            configurations.
        """
        maze = Maze.from_configs(configs)
        Logo_Drawer.draw_logo(maze, (configs.logo_start_point))
        self.create_path(maze)
        if not configs.is_perfect:
            self.braid_maze(maze)
        return maze

    def braid_maze(self, maze: Maze) -> None:
        """
        Braid the maze by removing dead ends to create loops.
        This method iterates through all cells in the maze, identifies
        dead ends (cells with only one open wall),
        and randomly removes the wall of the dead end to connect it to a
        neighboring cell, thus creating a loop in the maze.
        Args:
            maze (Maze): The maze to be braided, which will be modified
            in place.
        """
        for cell in maze.cells.values():
            if cell.node.is_locked:
                continue
            if not cell.is_a_dead_end():
                continue
            candidate_walls: list[Wall] = []
            for closed_wall in cell.get_closed_walls():
                dx, dy = DirectionsHelper.get_direction_delta(closed_wall)
                nx, ny = cell.node.x + dx, cell.node.y + dy
                if (nx, ny) not in maze.cells:
                    continue
                neighbor = maze.cells[(nx, ny)]
                if neighbor.node.is_locked:
                    continue
                candidate_walls.append(closed_wall)

            if not candidate_walls:
                continue

            wall_to_open = random.choice(candidate_walls)
            dx, dy = DirectionsHelper.get_direction_delta(wall_to_open)
            nx, ny = cell.node.x + dx, cell.node.y + dy
            neighbor = maze.cells[(nx, ny)]

            # Open a new connection to remove the dead end and add a loop.
            cell.open_wall(wall_to_open)
            neighbor.open_wall(
                    DirectionsHelper.get_opposite_direction(wall_to_open))

    def create_path(self, maze: Maze) -> None:
        """
        Generate the maze paths using a depth-first search (DFS) algorithm.
        This method starts from the entry cell and explores the maze by
        randomly visiting unvisited, unlocked neighboring cells.
        It uses a stack to keep track of the path being explored, allowing it
        to backtrack when it reaches a dead end (a cell with no unvisited
        neighbors). The algorithm continues until all reachable cells
        have been visited, resulting in a fully generated maze.
        Args:
            maze (Maze): The maze for which to generate paths,
            which will be modified in place to create the maze structure.
        """
        # If the seed is 0, generate a random seed for reproducibility.
        # Otherwise, use the provided seed to ensure the same maze
        # can be generated again.
        if maze.configs.seed == 0:
            maze.configs.seed = random.randint(1, 2147483647)
        else:
            random.seed(maze.configs.seed)
        # The visited set keeps track of cells that have been visited
        # during the maze generation process
        # to avoid cycles and ensure that the algorithm explores new paths.
        visited: set[Cell] = set()

        # These are the cells that are currently being explored. The algorithm
        # uses a stack to implement the depth-first search,
        # allowing the algorithm to backtrack when it reaches a dead end
        # (a cell with no unvisited, unlocked neighbors).
        stack: List[Cell] = []

        entry_cell = maze.cells[maze.configs.entry]
        stack.append(entry_cell)
        visited.add(entry_cell)
        entry_cell.node.is_visited = True

        # The main loop continues until there are no more cells to explore
        # (i.e., the stack is empty).
        while stack:
            # The current cell is the last cell added to the stack, which
            # is the most recently visited cell that has unvisited neighbors.
            current = stack[-1]
            cx, cy = current.node.x, current.node.y

            # Collect unvisited, unlocked neighbours within bounds
            neighbors: List[Wall] = []
            for direction in Wall:
                dx, dy = DirectionsHelper.get_direction_delta(direction)
                nx, ny = cx + dx, cy + dy
                if (nx, ny) in maze.cells:
                    neighbor_cell = maze.cells[(nx, ny)]
                    if (
                        neighbor_cell not in visited
                        and not neighbor_cell.node.is_locked
                    ):
                        neighbors.append(direction)
            # If there are unvisited, unlocked neighbors, choose one randomly
            # to continue the path.
            if neighbors:
                direction = random.choice(neighbors)
                dx, dy = DirectionsHelper.get_direction_delta(direction)
                nx, ny = cx + dx, cy + dy
                neighbor = maze.cells[(nx, ny)]

                # Remove walls on both sides to keep coherence
                current.open_wall(direction)
                neighbor.open_wall(
                        DirectionsHelper.get_opposite_direction(direction))

                visited.add(neighbor)
                neighbor.node.is_visited = True
                stack.append(neighbor)
            # If there are no unvisited, unlocked neighbors, backtrack by
            # popping the current cell from the stack and
            # exploring the previous cell.
            else:
                stack.pop()
