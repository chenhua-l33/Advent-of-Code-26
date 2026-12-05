# Advent of Code 2026

This activity has been created for fun

## Description

A from-scratch collection of solutions to the Advent of Code 2026 puzzles. Each day's puzzle is solved in Python, reading the personal puzzle input from a file and producing the required answer(s). The focus is on clear, self-contained implementations rather than golfing or speed.

The repository is organised as follows:

- `day{n}_solver.py` — the solver for the n-th day
- `day{n}_input.txt` — the personal puzzle input
- `README.md` — tracking progress

## Progress

| Day | Puzzle | Status | Notes |
|-----|--------|--------|-------|
| 01 | Dusty Shed | ✅ | `Counter` frequency ranking; product of top-3 and bottom-3 values |
| 02 | Fulminating Farmland | ✅ | Colour-cycle traversal via modulo; greedy farthest-first variant |
| 03 | Foggy Forest | ✅ | Corner scan for axis-aligned squares; 90° vector rotation for rotated square |
| 04 | Perilous Pier | ⬜ | ... |
| 05 | Rhythmic Factory | ⬜ | ... |

Status: ✅ cleared · 🟡 in progress · ⬜ not started

## Instructions

Run a given day's solution:

```bash
python3 day{i}_solver.py
```
Requirements:

- Python 3.9+ (uses built-in generics like `tuple[int, int]`)
- No third-party dependencies
