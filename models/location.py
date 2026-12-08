"""Represent tile locations on a layered Mahjong Solitaire board."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Location:
    """Represent a tile's anchor coordinates and layer on the board.

    Coordinates x and y increase rightward and downward from the
    top-left corner in half-tile units. The layer z increases upward
    from zero. Each tile has a 2 by 2 footprint.
    """

    x: int
    y: int
    z: int

    def __post_init__(self):
        """Reject negative coordinates or layers with a ValueError."""
        if any(item < 0 for item in [self.x, self.y, self.z]):
            raise ValueError("Invalid coordinates")
        # TODO: Validate the maximum board size.
