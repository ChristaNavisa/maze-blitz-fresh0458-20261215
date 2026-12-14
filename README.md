# 64-Maze Blitz solver

Bidirectional bitboard BFS on padded big integers with a flat
bidirectional cell-BFS fallback for corridor mazes, in pure
Python 3.13 standard library.

`main.py` reads the single batch file in `/input`, solves each maze
for the minimum 4-directional step count from `S` to `E` (or `-1`),
and writes one answer per line to the matching file in `/output`.
With no `/input` directory it reads standard input and writes
standard output, matching the listing's sample check.

Design notes and measurements are in `RESEARCH.md`.
