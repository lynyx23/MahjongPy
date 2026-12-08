"""Create boards by assigning shuffled tiles to named layouts."""

import random

from factories.tile_factory import create_full_tile_set
from layouts.turtle import TURTLE_LAYOUT
from models.board import Board
from models.layout import Layout


def create_full_board(
    layout: Layout = TURTLE_LAYOUT, seed: int | None = None
) -> Board:
    """Create a shuffled 144-tile board using the supplied layout.

    Use a local random generator so a seed reproduces the assignment
    without changing global random state. Raise ValueError if the
    tile and location counts differ. Solvability is not guaranteed.
    """
    tile_set = create_full_tile_set()
    if len(tile_set) != len(layout.locations):
        raise ValueError("Tile set not compatible with layout")

    random.Random(seed).shuffle(tile_set)
    board_dict = dict(zip(tile_set, layout.locations))
    return Board(board_dict)


# TODO: Implement custom board generation.
def create_custom_board(layout):
    """Return None until custom board generation is implemented.

    The layout argument is reserved for the future implementation.
    """
    return None
