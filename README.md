# MahjongPy

Author: Baciu-Ciongradi Tudor
Group: 3B4

MahjongPy is a Mahjong Solitaire game written in Python. Development currently
focuses on the logical foundation: representing tiles, generating the standard
tile set, and defining layered board layouts.

## Project structure

| Path | Purpose |
| --- | --- |
| `models/` | Tile categories and types, physical tiles, locations, named layouts, and board state. |
| `factories/` | Standard tile set generation and shuffled board construction with optional seeds. |
| `layouts/` | Turtle and small layout definitions. |
| `rules/` | Tile coverage and left/right blocking checks. |
| `tests/` | Automated tests for layout and board heights and tile coverage. |
| `main.py` | Placeholder entry point. |
