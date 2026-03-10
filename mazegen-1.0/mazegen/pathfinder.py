from .cell import Cell
from .directions_helper import DirectionsHelper
from .maze import Maze
from typing import List
from collections import deque
import heapq


class Pathfinder:
    """Pathfinder class to manage the use of BFS or A-star
    pathfinding algorithm"""

    @staticmethod
    def retrace_path(final: Cell) -> List[Cell]:
        """
        Retrace the path from the final cell back to the start cell
        using the parent references of each cell. This method is used
        after a pathfinding algorithm has found the exit cell, allowing us
        to construct the path taken from the entry to the exit.
        Args:
            final (Cell): The final cell (exit cell) from which to start
            retracing the path.
        Returns:
            List[Cell]: A list of cells representing the path from
            the entry to the exit.
        """
        path: List[Cell] = []
        while final.parent:
            previous: Cell = final.parent
            path.append(final)
            final = previous
        path.append(final)
        path.reverse()
        return path

    @staticmethod
    def get_distance(cell1: Cell, cell2: Cell) -> int:
        """
        Calculate the Manhattan distance between two cells, which is the sum
        of the absolute differences of their x and y coordinates.
        This heuristic is admissible for grid-based pathfinding where
        each step costs 1, making it suitable for use in the A*
        algorithm to estimate the cost from a cell to the exit.
        Args:
            cell1 (Cell): The first cell for which to calculate the distance.
            cell2 (Cell): The second cell for which to calculate the distance.
        Returns:
            int: The Manhattan distance between the two cells.
        """
        # manhattan length heuristic, admissible for grid-based pathfinding
        # where each step costs 1
        return abs(cell1.node.x - cell2.node.x) + abs(
            cell1.node.y - cell2.node.y)

    @staticmethod
    def bfs_pathfinding(maze: Maze) -> List[Cell]:
        """Find the shortest path from entry to exit using the
        Breadth-First Search (BFS) algorithm.
        This method uses a queue to explore the maze level by level,
        starting from the entry cell and visiting all neighboring cells
        before moving on to the next level. It marks cells as visited
        to avoid cycles and uses parent references to reconstruct the path
        once the exit is found.
        Args:
            maze (Maze): The maze to solve.
        Returns:
            List[Cell]: The shortest path from entry to exit, or an empty list
            if no path exists.
        """
        queue: deque[Cell] = deque([])
        start: Cell = maze.cells[maze.configs.entry]
        queue.append(start)

        start.node.bfs_visited = True

        while queue:
            curr: Cell = queue.popleft()
            if curr.node.is_exit:
                return Pathfinder.retrace_path(curr)
            cx, cy = curr.node.x, curr.node.y
            for dir in curr.get_available_directions():
                dx, dy = DirectionsHelper.get_direction_delta(dir)
                nx, ny = cx + dx, cy + dy
                neighbor_cell = maze.cells[(nx, ny)]
                if (
                    not neighbor_cell.node.bfs_visited
                    and not neighbor_cell.node.is_locked
                ):
                    neighbor_cell.node.bfs_visited = True
                    neighbor_cell.parent = curr
                    queue.append(neighbor_cell)
        return []  # No path found,

    @staticmethod
    def a_star_pathfinding(maze: Maze) -> List[Cell]:
        """Find the shortest path from entry to exit using the A* algorithm.
        Uses Manhattan distance as the heuristic, which is admissible on a grid
        where each step costs 1.
        Args:
            maze (Maze): The maze to solve.
        Returns:
            List[Cell]: The shortest path from entry to exit, or an empty list
            if no path exists.
        """
        start: Cell = maze.cells[maze.configs.entry]

        start.node.g_cost = 0
        start.node.h_cost = Pathfinder.get_distance(
            start, maze.cells[maze.configs.exit]
        )

        # Min-heap entries: (f_cost, tie_breaker, cell)
        # A min heap is a binary tree where the parent node is always less
        # than or equal to its children
        # tie_breaker ensures stable ordering when f_costs are equal
        counter = 0
        open_set: list[tuple[int, int, Cell]] = []
        heapq.heappush(open_set, (start.node.f_cost(), counter, start))

        exit_cell: Cell = maze.cells[maze.configs.exit]
        closed_set: set[Cell] = set()

        while open_set:
            _, _, current_cell = heapq.heappop(open_set)

            if current_cell in closed_set:
                continue
            closed_set.add(current_cell)

            if current_cell.node.is_exit:
                return Pathfinder.retrace_path(current_cell)

            cx, cy = current_cell.node.x, current_cell.node.y
            for dir in current_cell.get_available_directions():
                dx, dy = DirectionsHelper.get_direction_delta(dir)
                nx, ny = cx + dx, cy + dy
                neighbor_cell = maze.cells[(nx, ny)]

                if neighbor_cell in closed_set or neighbor_cell.node.is_locked:
                    continue

                tentative_g_cost = current_cell.node.g_cost + 1
                if tentative_g_cost < neighbor_cell.node.g_cost:
                    neighbor_cell.node.g_cost = tentative_g_cost

                    new_h_cost = Pathfinder.get_distance(neighbor_cell,
                                                         exit_cell)
                    neighbor_cell.node.h_cost = new_h_cost

                    neighbor_cell.parent = current_cell
                    counter += 1
                    neighbor_f_cost = neighbor_cell.node.f_cost()
                    heapq.heappush(open_set, (neighbor_f_cost, counter,
                                              neighbor_cell))
        return []  # No path found
