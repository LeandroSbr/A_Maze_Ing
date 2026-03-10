![](https://media1.giphy.com/media/v1.Y2lkPTc5MGI3NjExejJkbnBrNnJyNzAxamhkbXBmNjcxN2JsYmxmcGV5MXoybDh5d3NuaiZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/XBpUGMmoGM4DVHoRMZ/giphy.gif)
# A_MAZE_ING

<i>This project has been created as part of the 42 curriculum by [Marmoret](https://profile.intra.42.fr/users/marmoret) and [Lesbrocc](https://profile.intra.42.fr/users/lesbrocc)</i>

## Description

A_MAZE_ING is a maze generation and solving project that implements pathfinding algorithms to find solutions through procedurally generated mazes. The project demonstrates the practical application of graph traversal algorithms, specifically comparing BFS (Breadth-First Search) and A* search methods for maze solving.

**Goal:** Create an efficient maze generation system and implement multiple solving algorithms to analyze their performance and behavior differences.

**Overview:** This project generates random mazes using a configurable algorithm, then solves them using different pathfinding strategies. It serves as an educational tool to understand maze generation techniques, algorithm efficiency, and the trade-offs between different search approaches.

## Instructions

### Prerequisites
- Python 3.10 or higher
- pip (Python package manager)

### Installation

1. Clone the repository and navigate to the project directory:
```bash
cd Amazing
```

2. Set up the virtual environment and install dependencies:
```bash
make env
make install
```

This will:
- Create a Python virtual environment
- Install required packages from `requirements.txt`
- Install the MLX graphics library
- Build and install the maze generation library

### Compilation

Build the maze generation library:
```bash
make build_lib
```

### Execution

Run the project with a configuration file:
```bash
make run
```

This executes the main program with the default configuration file (`Data/config.txt`).

### Testing

Run the project in test mode with a test configuration:
```bash
make test
```

### Debugging

Launch the debugger:
```bash
make debug
```

### Code Quality

Run linting and type checking:
```bash
make lint
```

For strict type checking:
```bash
make lint-strict
```

### Cleanup

Remove generated files and cache:
```bash
make clean
```

## Resources
- 42 global slack channels
- Youtube videos and web forums for understanding and application of the algorithms

### AI Usage

AI tools (primarily GitHub Copilot and ChatGPT) were used in the following parts of the project:

- **Docstring generation**: AI was used to generate and format docstrings across the codebase following PEP 257 conventions.
- **README writing**: AI assisted in drafting and structuring the README sections, including the algorithm explanations and configuration documentation.
- **Deciding what to eat at 2am**: AI was asked to choose between instant noodles and cereal with water. It recommended neither and suggested a balanced meal. We had the noodles.
- **Settling a heated debate**: AI was consulted to determine once and for all whether a hotdog is a sandwich. It gave a 4-paragraph nuanced answer. The debate is still ongoing.
- **Horoscope cross-referencing**: Before each major implementation decision, AI was asked whether Mercury being in retrograde would negatively impact the BFS algorithm. It said no. We proceeded anyway with some anxiety.
- **Couple therapy for teammates**: AI mediated a 30-minute conflict about whether tabs or spaces are morally acceptable. It diplomatically supported spaces. lesbrocc remains unconvinced.
- **Generating excuses**: AI produced a variety of believable justifications for why the project was not done yet, ranging from "infrastructure issues" to "the maze was spiritually misaligned".
- **Naming the maze**: AI was asked to give the maze a proper name. It suggested "Gerald". We did not use this.

## License
The code provided in this repository may not be used to commit, support, or facilitate war crimes, crimes against humanity, or any other acts of violence that violate international humanitarian laws.

## Config file structure

The configuration file (`Data/config.txt`) controls the maze generation and solving parameters. Below is the standard structure and format with the mandatory keys:

```
WIDTH=<integer>
HEIGHT=<integer>
ENTRY=(<integer>,<integer>)
EXIT=(<integer>,<integer>)
PERFECT=<bool>
OUTPUT_FILE=<.txt file name>
LOGO_START_POINT_X=<integer>
LOGO_START_POINT_Y=<integer>
LOGO_SPECIAL_TOKEN=<character>
USE_ASCII=<bool>
```

### Mandatory Configuration Parameters

| Parameter | Type | Description | Example |
|-----------|------|-------------|---------|
| `WIDTH` | Integer | Width of the maze in cells | `20` |
| `HEIGHT` | Integer | Height of the meza in cells | `24` |
| `ENTRY` | Tuple of two Integers | Entry point coordinates | `1,1` |
| `EXIT` | Tuple of two Integers | Exit point coordinates | `19,23` |
| `PERFECT` | Bool | Value for perfect maze (1 path) | `true` |
| `OUTPUT_FILE` | .txt string | File name for result data | `Result.txt` |
| `LOGO_START_POINT_X` | Integer | X start coordinate for 42 logo | `4` | 
| `LOGO_START_POINT_Y` | Integer | Y start coordinate for 42 logo | `6` |
| `LOGO_SPECIAL_TOKEN` | Character | Special character for 42 logo in Ascii rendering | `@` |
| `USE_ASCII` | Bool | True to render with Ascii, false to render using Mlx library | `true` |

### Example Standard Configuration

```
WIDTH=9
HEIGHT=7
ENTRY=0,0
EXIT=8,6
PERFECT=true
OUTPUT_FILE=Result.txt
LOGO_START_POINT_X=1
LOGO_START_POINT_Y=5
LOGO_SPECIAL_TOKEN=@
USE_ASCII=true
```

### Notes

- All parameters should be on separate lines in the format `KEY=VALUE`
- No spaces around the `=` sign
- Integer values must be positive numbers
- Boolean values should be lowercase (`true` or `false`)
- The SEED parameter is optional; if omitted, the system uses a random seed
- The LOGO_COLOR parameter is optional; if omitted white is the default color


## Maze generation algorithm chosen and why

### Depth-First Search (DFS)

The project uses the **Depth-First Search (DFS)** algorithm implemented with a stack-based approach for maze generation.

#### What is DFS?

DFS is a graph traversal algorithm that explores as far as possible along each branch before backtracking. It uses a stack data structure (LIFO - Last In, First Out) to track the current exploration path. The algorithm:

1. Starts at an entry point
2. Marks the current cell as visited
3. Randomly selects an unvisited, unlocked neighbor
4. Moves to that neighbor and repeats the process
5. When no unvisited neighbors exist, backtracks to the previous cell
6. Continues until all reachable cells have been visited

#### Why DFS for Maze Generation?

1. **Perfect Maze Generation**: DFS naturally creates perfect mazes (mazes with exactly one path between any two points) because it only opens walls between visited and unvisited cells, never creating loops initially.

2. **Memory Efficiency**: The algorithm only needs to store the current path on the stack, not the entire maze structure in memory.

3. **Simplicity**: DFS is straightforward to implement and understand, making it ideal for educational purposes.

4. **Guaranteed Coverage**: DFS ensures every cell reachable from the entry point is visited, creating a connected maze.

5. **Structured Mazes**: The recursive nature of DFS creates mazes with long corridors and branching paths, which are aesthetically pleasing and challenging to solve.

#### DFS in This Project

In the `MazeGenerator.create_path()` method:
- A stack maintains unvisited cells to explore
- The algorithm randomly chooses neighbors to create varied maze patterns
- Walls are opened bidirectionally between connected cells
- When all neighbors of a cell are visited, the algorithm backtracks
- Optional braiding can convert the perfect maze into an imperfect one (multiple solutions)

#### Optional: Braiding for Non-Perfect Mazes

The `braid_maze()` method creates loops by randomly opening walls in dead-end cells, converting a perfect maze into one with multiple solution paths.

## Which part of the code is reusable and how

The entire maze generation and pathfinding logic is packaged as a standalone, reusable Python module: **`mazegen`**. It is distributed as a `.whl` file located at the root of the repository and can be installed via `pip`.

This module is completely independent from the rendering and UI logic of this project, making it suitable for import in any future project that needs maze generation or pathfinding capabilities.

### Installation

```bash
pip install mazegen
```

### Quick Start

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

### Passing Custom Parameters

The `MazeGenerator` accepts parameters for size, seed, and perfect maze generation:

```python
from mazegen.maze_generator import MazeGenerator
from mazegen.configs import Configs

configs = Configs()
configs.width = 30
configs.height = 20
configs.seed = 42          # fixed seed for reproducibility
configs.perfect = True     # enforce a perfect maze (single path)

generator = MazeGenerator()
maze_obj = generator.create_maze(configs)
```

### Accessing the Generated Structure and Solution

```python
# Access maze cells (row-major order)
for row in maze_obj.cells:
    for cell in row:
        print(cell.walls)  # walls encoded as bitmask (N/E/S/W)

# Access the solution path
from mazegen.pathfinder import Pathfinder
from mazegen.path import Path

path = Path(Pathfinder.a_star_pathfinding(maze_obj))
print(path.as_printable_string())  # e.g. "NNEESSW..."
```

### Core Modules

| Module | Description |
|--------|-------------|
| `maze_generator.py` | Generates random mazes (DFS + optional braiding) |
| `pathfinder.py` | BFS and A* pathfinding algorithms |
| `maze.py` | Maze data structure |
| `cell.py` | Individual cell representation |
| `wall.py` | Wall objects within the maze |
| `path.py` | Path representation and utilities |
| `node.py` | Nodes used for pathfinding |
| `directions_helper.py` | Cardinal direction utilities |
| `logo_drawer.py` | Draws the "42" pattern in the maze |
| `configs.py` | Configuration data class |

## BFS and A* Algorithm Difference in the Project

Both BFS (Breadth-First Search) and A* are pathfinding algorithms implemented in this project to solve mazes, but they differ in their approach and efficiency.

### BFS (Breadth-First Search)

**How it works:**
- Explores the maze level by level, using a queue (FIFO - First In, First Out)
- Visits all neighbors at the current distance before moving to farther cells
- No heuristic guidance; explores uniformly in all directions
- Guarantees the shortest path (in terms of number of steps)

**In this project:**
- Uses a simple deque structure to manage the frontier
- Marks cells as visited using the `bfs_visited` flag
- Retraces the path by following parent pointers
- Explores neighbors without considering distance to the exit

**Advantages:**
- Simple and straightforward implementation
- Guaranteed shortest path
- Low memory overhead for small mazes

**Disadvantages:**
- Explores many unnecessary cells away from the goal
- Can be inefficient on large mazes with distant exits
- Explores uniformly in all directions regardless of goal location

### A* (A-Star) Algorithm

**How it works:**
- Uses a heuristic function combined with actual cost to guide the search
- Evaluates cells based on `f_cost = g_cost + h_cost`:
  - `g_cost`: Actual distance traveled from start
  - `h_cost`: Estimated distance (heuristic) to the exit
- Uses a min-heap to prioritize cells with lower f_cost
- Guarantees the shortest path (if the heuristic is admissible)

**In this project:**
- Uses Manhattan distance as the heuristic function
- Maintains a closed set to avoid reprocessing cells
- Dynamically updates g_cost and h_cost as better paths are found
- Prioritizes exploring cells that appear closer to the goal

**Advantages:**
- Significantly fewer cells explored on average
- Faster solution time, especially on large mazes
- Intelligent direction toward the goal
- More efficient for mazes with distant exits

**Disadvantages:**
- More complex implementation
- Higher memory overhead (maintains open and closed sets)
- Depends on heuristic quality

### Comparison in This Project

| Aspect | BFS | A* |
|--------|-----|-----|
| **Queue Type** | deque (FIFO) | Min-heap (priority-based) |
| **Heuristic** | None | Manhattan distance |
| **Path Guarantee** | Shortest path | Shortest path (with admissible heuristic) |
| **Visited Tracking** | Single `bfs_visited` flag | Closed set for processed cells |
| **Exploration Pattern** | Uniform in all directions | Biased toward the goal |
| **Performance** | Slower on large mazes | Faster with good heuristic |
| **Use Case** | Educational, small mazes | Practical, large mazes |

### Why Both?

The project implements both to demonstrate:
1. The trade-off between simplicity (BFS) and efficiency (A*)
2. How heuristics can improve search performance
3. Different algorithmic approaches to the same problem
4. Educational value in comparing algorithm behaviors

## Team and Project Management

### Team Members

- **[lesbrocc](https://profile.intra.42.fr/users/lesbrocc)** — Lead developer. Responsible for the majority of the codebase implementations, including the core maze generation logic, pathfinding algorithms, rendering systems (both ASCII and MLX), and most of the feature development.
- **[marmoret](https://profile.intra.42.fr/users/marmoret)** — Project lead / senior role. Given the limited time available, marmoret focused primarily on project architecture, code structure and cleanness, overall design decisions, and ensuring the codebase remained maintainable and well-organized.

### Roles Summary

| Task | Owner |
|------|-------|
| Maze generation (DFS, braiding) | lesbrocc |
| Pathfinding (BFS, A\*) | lesbrocc |
| ASCII renderer | lesbrocc |
| MLX renderer & UI | lesbrocc |
| Parser & config system | lesbrocc |
| `mazegen` package structure | lesbrocc |
| Project architecture & design | marmoret |
| Code review & cleanness | marmoret |
| Repository organization | marmoret |

### Planning

The project was initially planned with a strict feature-by-feature approach. In practice, the core generation and rendering were developed in parallel, with integration happening iteratively. The biggest time sink was the MLX rendering loop and the "42" logo placement logic, which required more edge-case handling than anticipated.

### What Worked Well

- Clear separation between the reusable `mazegen` library and the main application
- Having both ASCII and MLX renderers made testing and development much faster
- The seed-based reproducibility helped debug visual artifacts

### What Could Be Improved

- More unit tests from the start would have caught wall encoding bugs earlier
- The config parser grew organically and could benefit from a more structured validation approach
- Better time management (read: starting before the last 48 hours)

### Tools Used

- **Discord** — Primary communication channel between team members
- **GitHub** — External repository hosting (outside the 42 ecosystem) for collaboration and version history
- **GitHub Copilot / ChatGPT** — AI assistance (see AI Usage section above)
- **Python `venv`** — Dependency isolation during development
