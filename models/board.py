"""Store the locations of physical Mahjong tiles on a board."""

from models.location import Location
from models.tile import Tile


class Board:
    """Store tile placements with lookups by tile and location.

    Expose max_height as the highest initial zero-based layer, or -1
    for an empty board.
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

    def get_max_height(self) -> int:
        """Return the initial highest layer, or -1 for an empty board."""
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

    def __iter__(self):
        """Return an iterator over the stored tile placements."""
        return iter(self._tile_locations)
