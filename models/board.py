"""Store the locations of physical Mahjong tiles on a board."""

import random

from models.location import Location
from models.tile import Tile


class Board:
    """Store tile placements with lookups by tile and location.

    Set needs_sync after removing a tile or shuffling the board.
    """

    def __init__(self, board_dict: dict[Tile, Location]):
        """Copy board_dict and index placements by tile and location.

        Raise ValueError if multiple tiles occupy the same location.
        """
        self._tile_locations = board_dict.copy()
        self._location_tiles = {
            location: tile for tile, location in self._tile_locations.items()
        }
        if len(self._location_tiles) != len(self._tile_locations):
            raise ValueError("Multiple tiles occupy the same location")
        self._max_height = max(
            (location.z for location in self._location_tiles), default=-1
        )
        self.needs_sync: bool = False

    def get_max_height(self) -> int:
        """Return the top layer at setup, or -1 for an empty board."""
        return self._max_height

    def __len__(self):
        """Return the number of stored tile placements."""
        return len(self._tile_locations)

    def get_tile(self, location: Location) -> Tile | None:
        """Return the tile at the location, or None if it is empty."""
        return self._location_tiles.get(location)

    def get_location(self, tile: Tile) -> Location | None:
        """Return the tile's location, or None if absent."""
        return self._tile_locations.get(tile)

    def remove_tile(self, tile: Tile) -> bool:
        """Remove the tile and return True if it was present.

        Set needs_sync on success. If the tile is absent, return False
        and leave the board unchanged.
        """
        location = self._tile_locations.pop(tile, None)
        if location is None:
            return False
        del self._location_tiles[location]
        self.needs_sync = True
        return True

    def shuffle_tiles(self) -> None:
        """Shuffle remaining tiles among occupied locations.

        Keep empty locations unchanged and set needs_sync so the
        renderer can rebuild the board.
        """
        locations = list(self._tile_locations.values())
        random.shuffle(locations)
        self._tile_locations = dict(zip(self._tile_locations, locations))
        self._location_tiles = {
            location: tile for tile, location in self._tile_locations.items()
        }
        self.needs_sync = True

    def __iter__(self):
        """Return an iterator over the remaining tiles."""
        return iter(self._tile_locations)
