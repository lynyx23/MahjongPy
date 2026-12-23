from pathlib import Path

import pygame
from cairosvg import svg2png
from io import BytesIO
from models.tile import Tile
from models.board import Board
from factories.board_factory import create_full_board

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


def load_svg(path: Path, size_x: int, size_y: int) -> pygame.Surface:
    png = svg2png(
        bytestring=open(path).read().encode("utf8"),
        output_width=size_x,
        output_height=size_y,
    )
    return pygame.image.load(BytesIO(png)).convert_alpha()


def get_tile() -> pygame.Surface:
    return load_svg(
        Path(__file__).resolve().parent / "assets" / "empty_tile.svg",
        IMAGE_SIZE[0],
        IMAGE_SIZE[1],
    )


def generate_tile_rects(
    board: Board, screen_rect: pygame.Rect
) -> dict[Tile, pygame.Rect]:
    """Return tile face rectangles in drawing order, centred in the window."""
    tile_locations = []

    for tile in board:
        location = board.get_location(tile)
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

    dx = screen_rect.centerx - bounding_box.centerx
    dy = screen_rect.centery - bounding_box.centery

    for rect in rects:
        rect.move_ip(dx, dy)

    return tile_rects


def scale_board(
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




if __name__ == "__main__":
    x = 1500
    y = 1100

    pygame.init()
    screen = pygame.display.set_mode((x, y), pygame.RESIZABLE)
    pygame.display.set_caption("Mahjong Py")
    clock = pygame.time.Clock()
    running = True

    board = create_full_board()
    image = get_tile()

    board_surface = pygame.Surface((1500, 1100), pygame.SRCALPHA)
    tile_rects = generate_tile_rects(board, board_surface.get_rect())

    for tile, rect in tile_rects.items():
        board_surface.blit(
            image,
            (rect.x - FACE_OFFSET[0], rect.y - FACE_OFFSET[1]),
        )

    scaled_board, board_rect = scale_board(board_surface, screen.get_rect())

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.WINDOWSIZECHANGED:
                scaled_board, board_rect = scale_board(
                    board_surface, screen.get_rect()
                )

            if event.type == pygame.KEYDOWN:
                keys = pygame.key.get_pressed()
                if keys[pygame.K_f]:
                    flip_x = True
                    flip_y = False
                    image = pygame.transform.flip(image, flip_x, flip_y)

                    face_offset_x = (
                        IMAGE_SIZE[0] - FACE_OFFSET[0] - EMPTY_TILE_FACE_PNG_WIDTH
                        if flip_x else FACE_OFFSET[0]
                    )
                    face_offset_y = (
                        IMAGE_SIZE[1] - FACE_OFFSET[1] - EMPTY_TILE_FACE_PNG_HEIGHT
                        if flip_y else FACE_OFFSET[1]
                    )

                    board_surface.fill((194, 11, 214))
                    for tile, rect in tile_rects.items():
                        board_surface.blit(
                            image,
                            (rect.x - face_offset_x, rect.y - face_offset_y),
                        )
                    scaled_board, board_rect = scale_board(
                        board_surface, screen.get_rect()
                    )

        screen.fill((194, 11, 214))

        screen.blit(scaled_board, board_rect)

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()
