# MahjongPy

Author: Baciu-Ciongradi Tudor  
Group: 3B4

MahjongPy is a Mahjong Solitaire game written in Python. It generates a
layered board and identifies legal moves. Work on the Pygame-ce interface is
underway.

## Phase 1 — Board generation and matching rules

The game generates 144 tiles with 42 distinct faces and shuffles them into
the Turtle layout. An optional seed reproduces the same arrangement. Each
tile occupies a 2×2 footprint on one layer, and the board supports lookups
by tile or location.

The rules identify every removable pair once. Both tiles must be free,
meaning no higher tile overlaps them and at least one side (left or right)
is open. The faces must match, with two exceptions. Any two flowers match,
and any two seasons match.

## Phase 2 — Board rendering (in progress)

The renderer maps each tile to a rectangle and draws the layers in order.
  The blank tile SVG supplies the visible sides and shadow.
Pressing **F** cycles through four perspectives. The renderer adjusts the
  drawing order and the direction of the tile sides and shadows.
The renderer caches the board image. When the window is resized, it scales
  and centers the board while preserving its aspect ratio.

The 42 face illustrations are in place. Loading and drawing them, selecting
tiles with the mouse, and highlighting legal moves are still in progress.

## Project structure

| Path | Purpose |
| --- | --- |
| `main.py` | Opens the Pygame window and handles drawing, resizing, and keyboard input. |
| `models/` | Defines tiles, face types, locations, layouts, and board state. |
| `factories/` | Creates the standard tile set and shuffles tiles into a layout. |
| `layouts/` | Defines the Turtle and small board layouts. |
| `rules/` | Checks tile freedom, matches faces, and lists removable pairs. |
| `rendering/` | Loads SVG artwork, tracks perspective, and draws and scales the board. |
| `assets/` | Contains the blank tile SVG, tile face illustrations, and artwork credits. |
| `docs/` | Contains notes on board rendering and tile placement. |

## Asset attribution

[碧海风](https://commons.wikimedia.org/wiki/User:碧海风) created the Mahjong tile
faces, licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
See [Asset credits](assets/CREDITS.md) for the original files and licensing details.
