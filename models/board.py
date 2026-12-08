"""Store the locations of physical Mahjong tiles on a board."""


class Board:
    """Associate physical tiles with locations in an ordered layout."""

    def __init__(self, tiles, layout):
        """
        Pair tiles with their corresponding layout locations.

        Raise ValueError if the tile and location counts differ.
        """

        if len(tiles) != len(layout):
            raise ValueError("Tile set not compatible with layout")

        self._tile_locations = dict(zip(tiles, layout))

    def __len__(self):
        """Return the number of stored tile placements."""
        return len(self._tile_locations)

    def get_tile(self, location):
        """Return the tile at the location, or None if it is empty."""
        return next(
            (
                tile
                for tile, position in self._tile_locations.items()
                if position == location
            ),
            None,
        )

    def get_location(self, tile):
        """Return the tile's location, or None if absent."""
        return self._tile_locations.get(tile)
