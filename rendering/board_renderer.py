from models.board import Board
import pygame
from models.tile import Tile
from rendering.assets import get_empty_tile_surface
from rendering.perspective import Perspective, PerspectiveType

EMPTY_TILE_SVG_SIZE = (366, 476)
EMPTY_TILE_FACE_SVG_RECT = pygame.Rect(34, 40, 228, 336)
EMPTY_TILE_FACE_PNG_WIDTH = 72
SCALE = EMPTY_TILE_FACE_PNG_WIDTH / EMPTY_TILE_FACE_SVG_RECT.width
EMPTY_TILE_FACE_PNG_HEIGHT = round(EMPTY_TILE_FACE_SVG_RECT.height * SCALE)
IMAGE_SIZE = (
    round(EMPTY_TILE_SVG_SIZE[0] * SCALE),
    round(EMPTY_TILE_SVG_SIZE[1] * SCALE),
)
FACE_OFFSET = (
    round(EMPTY_TILE_FACE_SVG_RECT.x * SCALE),
    round(EMPTY_TILE_FACE_SVG_RECT.y * SCALE),
)
TILE_GAP = 2
TILE_DEPTH = 10


class BoardRenderer:
    def __init__(self, board: Board, screen: pygame.Surface):
        self.board = board
        self.screen = screen
        self.image = get_empty_tile_surface(IMAGE_SIZE[0], IMAGE_SIZE[1])
        self.perspective = Perspective(PerspectiveType.BOTTOM_RIGHT)

    def generate_tile_rects(
        self,
    ) -> dict[Tile, pygame.Rect]:
        """Return tile face rectangles in drawing order, centred in the window."""
        tile_locations = []

        for tile in self.board:
            location = self.board.get_location(tile)
            if location is not None:
                tile_locations.append((tile, location))

        tile_locations.sort(
            key=lambda tile_location: (
                tile_location[1].z,
                tile_location[1].x,
                tile_location[1].y,
            ),
        )

        tile_rects = {}

        for tile, location in tile_locations:
            x = round(
                location.x * (EMPTY_TILE_FACE_PNG_WIDTH + TILE_GAP) / 2
                - location.z * TILE_DEPTH
            )
            y = round(
                location.y * (EMPTY_TILE_FACE_PNG_HEIGHT + TILE_GAP) / 2
                - location.z * TILE_DEPTH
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

        bounding_box = body_rects[0].unionall(body_rects[1:])

        bounding_box.move_ip(-FACE_OFFSET[0], -FACE_OFFSET[1])
        bounding_box.width += IMAGE_SIZE[0] - EMPTY_TILE_FACE_PNG_WIDTH
        bounding_box.height += IMAGE_SIZE[1] - EMPTY_TILE_FACE_PNG_HEIGHT

        screen_rect = self.screen.get_rect()
        dx = screen_rect.centerx - bounding_box.centerx
        dy = screen_rect.centery - bounding_box.centery

        for rect in rects:
            rect.move_ip(dx, dy)

        return tile_rects

    def scale_board(
        self,
        board_surface: pygame.Surface,
        screen_rect: pygame.Rect,
    ) -> tuple[pygame.Surface, pygame.Rect]:
        """Scale the board to fit the window while preserving its proportions."""
        scale = min(
            screen_rect.width / board_surface.get_width(),
            screen_rect.height / board_surface.get_height(),
        )

        size = (
            max(1, round(board_surface.get_width() * scale)),
            max(1, round(board_surface.get_height() * scale)),
        )

        scaled_surface = pygame.transform.smoothscale(board_surface, size)
        destination = scaled_surface.get_rect(center=screen_rect.center)

        return scaled_surface, destination

    def render_board(self):
        board_surface = pygame.Surface((1500, 1100), pygame.SRCALPHA)
        tile_rects = self.generate_tile_rects()

        for tile, rect in tile_rects.items():
            board_surface.blit(
                self.image,
                (rect.x - FACE_OFFSET[0], rect.y - FACE_OFFSET[1]),
            )

        scaled_board, board_rect = self.scale_board(
            board_surface, self.screen.get_rect()
        )

        self.screen.blit(scaled_board, board_rect)
