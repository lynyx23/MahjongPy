"""Represent individual physical Mahjong tiles."""

from dataclasses import dataclass

from models.tile_type import TileType


@dataclass(frozen=True)
class Tile:
    """Represent a physical tile with its identifier and face type."""

    tile_id: int
    tile_type: TileType
