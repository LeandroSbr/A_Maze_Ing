# mazegen

A Python package for generating and solving mazes.

## Features

- **Maze Generation**: Generate random mazes using various algorithms
- **Pathfinding**: Find paths through mazes using pathfinding algorithms
- **Visualization**: Draw and visualize mazes with ASCII or graphical output
- **Configurable**: Easy configuration for maze size, generation methods, and more

## Installation

```bash
pip install mazegen
```

## Quick Start

```python
from mazegen import maze_generator, maze, pathfinder

# Generate a maze
generator = maze_generator.MazeGenerator(width=20, height=20)
maze_obj = generator.generate()

# Find a path through the maze
pf = pathfinder.Pathfinder(maze_obj)
path = pf.find_path()

# Draw the maze
from mazegen import logo_drawer
drawer = logo_drawer.LogoDrawer(maze_obj)
drawer.draw()
```

## Core Modules

- **maze_generator.py**: Generates random mazes
- **pathfinder.py**: Finds paths through mazes
- **maze.py**: Represents a maze structure
- **cell.py**: Individual maze cells
- **wall.py**: Wall objects within the maze
- **path.py**: Path representation
- **node.py**: Nodes for pathfinding
- **directions_helper.py**: Direction utilities
- **logo_drawer.py**: Maze visualization and drawing
- **configs.py**: Configuration settings

## License

See LICENSE file for details.
