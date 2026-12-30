"""Manage tile selection and pair removal for a Mahjong board."""

from models.board import Board
from models.tile import Tile
from rules.rules import available_pairs, can_remove_tiles, is_tile_free


class BoardLogic:
    """Manage selected tiles and apply board removal rules."""

    def __init__(self, board: Board):
        """Initialize selection state for the given board."""
        self.board = board
        self.selected_tiles = set()

    def select_tile(self, tile: Tile) -> None:
        """Select a tile and attempt to remove a completed pair."""
        self.selected_tiles.add(tile)
        if len(self.selected_tiles) == 2:
            self.remove_pair()

    def clear_selected(self) -> None:
        """Clear the current tile selection."""
        self.selected_tiles = set()

    def remove_pair(self):
        """Remove a legal selected pair, then clear the selection."""
        if can_remove_tiles(*self.selected_tiles, self.board):
            for tile in self.selected_tiles:
                self.board.remove_tile(tile)
        self.selected_tiles.clear()

    def get_free_tiles(self) -> set[Tile]:
        """Return all free tiles"""
        return {tile for tile in self.board if is_tile_free(tile, self.board)}

    def get_pair_count(self) -> int:
        """Return the number of pairs on the board."""
        return len(available_pairs(self.board))
