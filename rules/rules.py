"""Check tile freedom and matching pairs on the current board."""

from models.board import Board
from models.location import Location
from models.tile import Tile
from models.tile_type import TileCategory


def blocked_left(location: Location, board: Board) -> bool:
    """Return whether a tile at location is blocked on its left.

    Only tiles currently on the same layer can block the side.
    """
    if location.x < 2:
        return False

    return any(
        board.get_tile(Location(location.x - 2, neighbour_y, location.z))
        is not None
        for neighbour_y in (
            location.y - 1,
            location.y,
            location.y + 1,
        )
        if neighbour_y >= 0
    )


def blocked_right(location: Location, board: Board) -> bool:
    """Return whether a tile at location is blocked on its right.

    Only tiles currently on the same layer can block the side.
    """
    return any(
        board.get_tile(Location(location.x + 2, neighbour_y, location.z))
        is not None
        for neighbour_y in (
            location.y - 1,
            location.y,
            location.y + 1,
        )
        if neighbour_y >= 0
    )


def covered(location: Location, board: Board) -> bool:
    """Return whether any higher tile overlaps the given location.

    Check occupied locations up to the board's initial highest layer,
    including across gaps between layers.
    """
    return any(
        board.get_tile(Location(neighbour_x, neighbour_y, neighbour_z))
        is not None
        for neighbour_z in range(location.z + 1, board.max_height() + 1)
        for neighbour_x in (location.x - 1, location.x, location.x + 1)
        if neighbour_x >= 0
        for neighbour_y in (location.y - 1, location.y, location.y + 1)
        if neighbour_y >= 0
    )


def is_free(location: Location, board: Board) -> bool:
    """Return whether an occupied location holds a free tile.

    A free tile is uncovered and has at least one open horizontal side.
    """
    return (
        board.get_tile(location) is not None
        and not covered(location, board)
        and (
            not blocked_left(location, board)
            or not blocked_right(location, board)
        )
    )


def can_remove_tiles(tile1: Tile, tile2: Tile, board: Board) -> bool:
    """Return whether two distinct, present, free tiles form a pair.

    Tiles must share a category and value, except that any two flowers
    or any two seasons match.
    """
    if (
        tile1.tile_id == tile2.tile_id
        or tile1.tile_type.category != tile2.tile_type.category
    ):
        return False
    if tile1.tile_type.category not in (
        TileCategory.FLOWER,
        TileCategory.SEASON,
    ):
        if tile1.tile_type.value != tile2.tile_type.value:
            return False

    location1 = board.get_location(tile1)
    location2 = board.get_location(tile2)
    if location1 is None or location2 is None:
        return False

    return is_free(location1, board) and is_free(location2, board)
