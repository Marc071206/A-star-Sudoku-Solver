# A* Sudoku Solver

A Python program that solves 9x9 Sudoku puzzles using the A* search algorithm.

Group assignment

## My Contribution

Group project. I implemented the A* search algorithm: the priority-queue search loop, the heuristic function and MRV-based cell expansion.

## Features

- A* search with a priority queue (`heapq`)
- Heuristic: number of empty cells remaining
- Minimum Remaining Values (MRV) cell selection to expand the most constrained cell first
- Dead-end pruning when a cell has no valid candidates
- Solution validator that checks every row, column and 3x3 box
- Built-in test set of 10 puzzles
- Reports nodes expanded, peak open list size and run time for each puzzle

## How It Works

- Each state is a 9x9 grid stored as a tuple of 81 values (0 = empty)
- g(n) = number of filled cells, h(n) = number of empty cells
- At each step, the state with the lowest f(n) = g(n) + h(n) is popped
- The cell with the fewest candidates is filled with each possible value, producing new states
- A node limit (default 2,000,000) stops the search if no solution is found

## How to Run

Requires Python 3.

```bash
python astar_sudoku.py
```

The program solves all 10 test puzzles and prints the start state, goal state, validity check and statistics.

## My Contribution
Independently developed the A* search algorithm component for the solver.
