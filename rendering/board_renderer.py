"""Draw layered Mahjong tiles and scale the board to fit the window."""

import pygame

from models.board import Board
from models.tile import Tile, TileType
from rendering.assets import get_empty_tile_surface, get_tile_face_surface
from rendering.perspective import Perspective, PerspectiveType

EMPTY_TILE_SVG_SIZE = (366, 476)
"""Width and height of the full SVG viewBox in SVG units."""

EMPTY_TILE_FACE_SVG_RECT = pygame.Rect(34, 40, 228, 336)
"""Tile face bounds in SVG units, excluding the sides and shadow."""

EMPTY_TILE_FACE_PNG_WIDTH = 72
"""Target face width in pixels before the board fits the window."""

SCALE = EMPTY_TILE_FACE_PNG_WIDTH / EMPTY_TILE_FACE_SVG_RECT.width
"""Pixels per SVG unit needed to reach the target face width."""

EMPTY_TILE_FACE_PNG_HEIGHT = round(EMPTY_TILE_FACE_SVG_RECT.height * SCALE)
"""Face height in pixels at the original aspect ratio."""

FACE_BORDER = 4
"""Pixels of the blank tile's black outline covered on each side."""

FACE_TEXTURE_SIZE = (
    EMPTY_TILE_FACE_PNG_WIDTH + 2 * FACE_BORDER,
    EMPTY_TILE_FACE_PNG_HEIGHT + 2 * FACE_BORDER,
)
"""Size of the artwork including its own black outline."""

IMAGE_SIZE = (
    round(EMPTY_TILE_SVG_SIZE[0] * SCALE),
    round(EMPTY_TILE_SVG_SIZE[1] * SCALE),
)
"""Full tile image size in pixels, including the sides and shadow."""

FACE_OFFSET = (
    round(EMPTY_TILE_FACE_SVG_RECT.x * SCALE),
    round(EMPTY_TILE_FACE_SVG_RECT.y * SCALE),
)
"""Pixel offset from the unflipped image origin to the face origin."""

TILE_GAP = 2
"""Gap in pixels between adjacent faces on the same layer."""

TILE_DEPTH = 8
"""Pixel shift along each axis per layer, directed by perspective."""


class BoardRenderer:
    """Cache the board at its original size and at the window size."""

    def __init__(self, board: Board, screen: pygame.Surface):
        """Prepare the bottom-right view for the given screen."""
        self.board = board
        self.screen = screen
        self.board_surface = pygame.Surface((1500, 1100), pygame.SRCALPHA)
        self.base_image = get_empty_tile_surface(IMAGE_SIZE[0], IMAGE_SIZE[1])
        self.base_highlighted_image = self.base_image.copy()
        self.base_highlighted_image.fill(
            (255, 230, 100, 255), special_flags=pygame.BLEND_RGBA_MULT
        )
        self.highlighted_image = self.base_highlighted_image
        self.image = self.base_image
        self.face_offset = FACE_OFFSET
        self.perspective = Perspective(PerspectiveType.BOTTOM_RIGHT)

        self.text = "Available pairs: "
        self.text_font = pygame.font.Font(None, 25)
        self.text_surface: pygame.Surface
        self.text_rect: pygame.Rect

        self.tile_rects: dict[Tile, pygame.Rect]
        self.scaled_board: pygame.Surface
        self.board_rect: pygame.Rect
        self.highlighted_tiles: set[Tile] = set()

        self.tile_faces: dict[TileType, pygame.Surface] = {
            tile_type: get_tile_face_surface(
                tile_type, FACE_TEXTURE_SIZE[0], FACE_TEXTURE_SIZE[1]
            )
            for tile_type in {tile.tile_type for tile in self.board}
        }

        self.rebuild_board()

    def change_perspective(self) -> None:
        """Cycle the perspective and rebuild both cached surfaces."""
        self.perspective.next()
        flip_x, flip_y = self.perspective.type.value
        self.image = pygame.transform.flip(self.base_image, flip_x, flip_y)
        self.highlighted_image = pygame.transform.flip(
            self.base_highlighted_image, flip_x, flip_y
        )
        self.face_offset = (
            IMAGE_SIZE[0] - FACE_OFFSET[0] - EMPTY_TILE_FACE_PNG_WIDTH
            if flip_x
            else FACE_OFFSET[0],
            IMAGE_SIZE[1] - FACE_OFFSET[1] - EMPTY_TILE_FACE_PNG_HEIGHT
            if flip_y
            else FACE_OFFSET[1],
        )
        self.rebuild_board()

    def generate_tile_rects(self) -> dict[Tile, pygame.Rect]:
        """Return tile face rectangles in drawing order.

        Coordinates are relative to the unscaled board surface.
        Center the main body so projecting tiles on the edges do
        not shift the board.
        """
        tile_locations = []

        for tile in self.board:
            location = self.board.get_location(tile)
            if location is not None:
                tile_locations.append((tile, location))

        flip_x, flip_y = self.perspective.type.value
        tile_locations.sort(
            key=lambda tile_location: (
                tile_location[1].z,
                tile_location[1].x * (-1 if flip_x else 1),
                tile_location[1].y * (-1 if flip_y else 1),
            ),
        )

        tile_rects = {}

        for tile, location in tile_locations:
            x = round(
                location.x * (EMPTY_TILE_FACE_PNG_WIDTH + TILE_GAP) / 2
                - location.z * TILE_DEPTH * (-1 if flip_x else 1)
            )
            y = round(
                location.y * (EMPTY_TILE_FACE_PNG_HEIGHT + TILE_GAP) / 2
                - location.z * TILE_DEPTH * (-1 if flip_y else 1)
            )

            tile_rects[tile] = pygame.Rect(
                x,
                y,
                EMPTY_TILE_FACE_PNG_WIDTH,
                EMPTY_TILE_FACE_PNG_HEIGHT,
            )

        if not tile_rects:
            return tile_rects

        rects = list(tile_rects.values())
        body_rects = [
            tile_rects[tile]
            for tile, location in tile_locations
            if location.z == 0 and location.y % 2 == 0
        ]

        body_rects = body_rects or rects
        bounding_box = body_rects[0].unionall(body_rects[1:])

        bounding_box.move_ip(-self.face_offset[0], -self.face_offset[1])
        bounding_box.width += IMAGE_SIZE[0] - EMPTY_TILE_FACE_PNG_WIDTH
        bounding_box.height += IMAGE_SIZE[1] - EMPTY_TILE_FACE_PNG_HEIGHT

        surface_rect = self.board_surface.get_rect()
        dx = surface_rect.centerx - bounding_box.centerx
        dy = surface_rect.centery - bounding_box.centery

        for rect in rects:
            rect.move_ip(dx, dy)

        return tile_rects

    def scale_board(self) -> tuple[pygame.Surface, pygame.Rect]:
        """Return the scaled board and its centred screen rectangle.

        Preserve the aspect ratio when fitting the board to the window.
        """
        screen_rect = self.screen.get_rect()
        screen_rect.height = max(1, screen_rect.height - 40)
        scale = min(
            screen_rect.width / self.board_surface.get_width(),
            screen_rect.height / self.board_surface.get_height(),
        )

        size = (
            max(1, round(self.board_surface.get_width() * scale)),
            max(1, round(self.board_surface.get_height() * scale)),
        )

        scaled_surface = pygame.transform.smoothscale(self.board_surface, size)
        destination = scaled_surface.get_rect(center=screen_rect.center)

        return scaled_surface, destination

    def rebuild_board(self) -> None:
        """Recalculate tile geometry and redraw the board."""
        self.tile_rects = self.generate_tile_rects()
        self.redraw_board()

    def redraw_board(self) -> None:
        """Redraw the tiles after a board or perspective change."""
        self.board_surface.fill((0, 0, 0, 0))
        for tile, rect in self.tile_rects.items():
            image = (
                self.highlighted_image
                if tile in self.highlighted_tiles
                else self.image
            )
            self.board_surface.blit(
                image,
                (rect.x - self.face_offset[0], rect.y - self.face_offset[1]),
            )
            face = self.tile_faces[tile.tile_type]
            self.board_surface.blit(face, face.get_rect(center=rect.center))
        self.resize()

    def resize(self) -> None:
        """Fit the cached board to the current window."""
        self.scaled_board, self.board_rect = self.scale_board()
        self.text_surface = pygame.Surface(
            (max(1, self.screen.get_width()), 40)
        )
        self.text_rect = self.text_surface.get_rect(
            bottomleft=self.screen.get_rect().bottomleft
        )

    def render_board(self) -> None:
        """Draw the cached scaled board."""
        if self.board.needs_sync:
            self.rebuild_board()
        self.screen.blit(self.scaled_board, self.board_rect)
        self.text_surface.fill((80, 80, 80, 1))
        text_image = self.text_font.render(self.text, True, (255, 255, 255, 1))
        self.text_surface.blit(
            text_image,
            text_image.get_rect(center=self.text_surface.get_rect().center),
        )
        self.screen.blit(self.text_surface, self.text_rect)

    def get_tile_at_coordinates(self, x: int, y: int) -> Tile | None:
        """Return the topmost tile face at screen coordinates."""
        if not self.board_rect.collidepoint(x, y):
            return None

        width, height = self.board_surface.get_size()
        board_x = (x - self.board_rect.x) * width // self.board_rect.width
        board_y = (y - self.board_rect.y) * height // self.board_rect.height

        for tile, rect in reversed(self.tile_rects.items()):
            if rect.collidepoint(board_x, board_y):
                return tile
        return None

    def set_highlighted_tiles(self, tiles: set[Tile]) -> None:
        """Replace the highlighted tiles with the current selection."""
        self.highlighted_tiles = set(tiles)
        self.redraw_board()

    def set_text(self, text: str) -> None:
        """Set the text displayed in the bottom surface."""
        # WIP only showing available pair count
        self.text = f"Available pairs: {text}"
