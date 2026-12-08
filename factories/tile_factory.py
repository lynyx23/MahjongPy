"""Create the standard Mahjong tile set in a deterministic order."""

from models.tile import Tile
from models.tile_type import TileCategory, TileType


def create_full_tile_set() -> list[Tile]:
    """Return a list of 144 tiles in a deterministic manner.

    Create four copies of each suited, wind, and dragon face, and one
    copy of each flower and season face. Assign IDs from 0 through 143.
    """
    tiles = []
    template = (
        (TileCategory.DOTS, 4, range(1, 10)),
        (TileCategory.BAMBOO, 4, range(1, 10)),
        (TileCategory.CHARACTERS, 4, range(1, 10)),
        (TileCategory.WIND, 4, ("north", "south", "east", "west")),
        (TileCategory.DRAGON, 4, ("red", "green", "white")),
        (TileCategory.FLOWER, 1, range(1, 5)),
        (TileCategory.SEASON, 1, ("spring", "summer", "autumn", "winter")),
    )

    idx = 0
    for category, pairs, values in template:
        for _ in range(pairs):
            for value in values:
                tile_type = TileType(category, value)
                tile = Tile(idx, tile_type)
                tiles.append(tile)
                idx = idx + 1

    return tiles
