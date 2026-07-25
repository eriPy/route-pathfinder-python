# Route Pathfinder (Python)

A recursive pathfinding algorithm built from scratch in Python that finds all possible routes between two points in a branching, multi-level graph (intersections → streets → ordered stops). Includes backtracking logic, cycle detection, and route comparison visualized with matplotlib.

## Why this project exists

This repo documents a hands-on path into algorithms and data structures, starting from plain Python fundamentals and working up toward graph traversal, recursion, and backtracking — with the long-term goal of applying these concepts to backend systems and, eventually, recommendation-style algorithms.

Rather than jumping straight into abstract exercises, each stage of this project was built around a concrete, relatable scenario: finding a route between two points, similar to how a maps app calculates directions.

## Progression covered

1. **Single-path chains** — a simple key-to-value dictionary (`"A": "B"`), used to learn how to trace a path backward from a destination to its origin using recursion.
2. **Branching graphs** — nodes with multiple possible next steps (`"A": ["B", "C"]`), introducing the idea of exploring more than one option instead of a single fixed chain.
3. **Multi-level route structures** — a more realistic model (`intersection -> street -> ordered list of stops`), where getting from one place to another means respecting the order of stops along a street, not just jumping between named points.
4. **Finding the first valid route** — a recursive function that returns the first path it finds between an origin and a destination.
5. **Finding all valid routes (this repo's main script)** — extending the above using **backtracking**: instead of stopping at the first match, the algorithm explores every branch, keeps a shared path list that grows and shrinks (`append` / `del`) as it moves forward and backtracks, and records a snapshot (`copy()`) of every valid path it finds.
6. **Basic visualization** — comparing the number of steps each discovered route takes using a `matplotlib` bar chart.

## What's next

- Adding weighted properties to each route (distance, time) instead of just counting steps.
- Comparing routes not just by number of stops, but by combined weighted criteria (time + distance + traffic probability).
- Eventually applying similar graph/traversal concepts to recommendation-style problems (e.g. "similar items," "related categories") as a longer-term learning goal.

## Running it

```bash
pip install -r requirements.txt
python main.py
```

## Tech

- Python 3 (fully typed with type hints)
- matplotlib (for route comparison charts)