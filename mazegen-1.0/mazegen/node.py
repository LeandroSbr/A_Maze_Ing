from dataclasses import dataclass
from typing import Optional


@dataclass
class Node:
    x: int
    """X coordinate of the node in the maze."""
    y: int
    """Y coordinate of the node in the maze."""
    parent: Optional["Node"] = None
    """Reference to the parent node in the path, used for backtracking during
    maze generation."""
    is_visited: bool = False
    """Indicates whether the node has been visited during maze generation."""
    is_locked: bool = False
    """Indicates whether the node is locked, meaning it cannot be part of the
    path during maze generation."""
    is_entry: bool = False
    """Indicates whetere the node's coordinates are the maze's entry ones"""
    is_exit: bool = False
    """Indicates whetere the node's coordinates are the maze's exit ones"""
    bfs_visited: bool = False
    """Flag to check if the node has been visited during BFS"""
    is_path: bool = False
    """Check the node as part of the exit path"""
    is_animated: bool = False
    """Check the node as animated during path animation"""
    g_cost: int = 4815162342
    """Cost from the start node to this node (used in A*)."""
    h_cost: int = 0
    """Heuristic estimated cost from this node to the exit (used in A*)."""

    def f_cost(self) -> int:
        """Total cost function for A* (g_cost + h_cost)."""
        return self.g_cost + self.h_cost
