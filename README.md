# MahjongPy

Author: Baciu-Ciongradi Tudor
Group: 3B4

MahjongPy is a Mahjong Solitaire game written in Python. Development currently
focuses on the logical foundation: representing tiles, generating the standard
tile set, defining layered board layouts, and identifying legal matching pairs.

## Phase 1

Implemented the tile and board models, standard 144-tile set generation, and
Turtle and small layouts using layered coordinates with 2×2 tile footprints.
Board generation supports seeded shuffling for reproducible placements. The
rules check coverage, side blocking, tile freedom, and matching, including the
special flower and season rules, and list available pairs without duplicates.

## Project structure

| Path | Purpose |
| --- | --- |
| `models/` | Tile categories and types, physical tiles, locations, named layouts, and board state. |
| `factories/` | Standard tile set generation and shuffled board construction with optional seeds. |
| `layouts/` | Turtle and small layout definitions. |
| `rules/` | Coverage, side blocking, tile freedom, matching, and available pair detection. |
| `tests/` | |
| `main.py` | Placeholder entry point. |
