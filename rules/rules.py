"""Check tile coverage and horizontal blocking on the current board."""

from models.location import Location
from models.tile import Tile


def blocked_left(
    location: Location, location_tiles: dict[Location, Tile]
) -> bool:
    """Return whether a tile at location is blocked on its left.

    Use location_tiles as the current mapping of occupied locations to
    tiles. Only neighbours on the same layer can block the side.
    """
    if location.x < 2:
        return False

    return any(
        Location(location.x - 2, neighbour_y, location.z) in location_tiles
        for neighbour_y in (
            location.y - 1,
            location.y,
            location.y + 1,
        )
        if neighbour_y >= 0
    )


def blocked_right(
    location: Location, location_tiles: dict[Location, Tile]
) -> bool:
    """Return whether a tile at location is blocked on its right.

    Use location_tiles as the current mapping of occupied locations to
    tiles. Only neighbours on the same layer can block the side.
    """
    return any(
        Location(location.x + 2, neighbour_y, location.z) in location_tiles
        for neighbour_y in (
            location.y - 1,
            location.y,
            location.y + 1,
        )
        if neighbour_y >= 0
    )


def covered(
    location: Location,
    location_tiles: dict[Location, Tile],
    max_height: int,
) -> bool:
    """Return whether any higher tile overlaps the given location.

    Use location_tiles as the current mapping of occupied locations to
    tiles. Set max_height to an upper bound on their zero-based layers;
    -1 represents an empty board. Check every layer above location up
    to and including this bound, even across gaps between layers.
    """
    return any(
        Location(neighbour_x, neighbour_y, neighbour_z) in location_tiles
        for neighbour_z in range(location.z + 1, max_height + 1)
        for neighbour_x in (location.x - 1, location.x, location.x + 1)
        if neighbour_x >= 0
        for neighbour_y in (location.y - 1, location.y, location.y + 1)
        if neighbour_y >= 0
    )
