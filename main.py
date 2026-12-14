from pathlib import Path

import pygame
from cairosvg import svg2png
from io import BytesIO
from models.tile import Tile
from factories.board_factory import create_full_board


def load_svg(path: Path, size_x: int, size_y: int) -> pygame.Surface:
    png = svg2png(
        bytestring=open(path).read().encode("utf8"),
        output_width=size_x,
        output_height=size_y,
    )
    image = pygame.image.load(BytesIO(png))
    return image.subsurface(image.get_bounding_rect(min_alpha=127))

def get_tile() -> pygame.Surface:
    return load_svg(
            Path(__file__).resolve().parent / "assets" / "empty_tile.svg",
            100,
            100,
        )

def generate_tile_set() -> list[Tile]:
    tiles = []
    for tile in board:
        location = board.get_location(tile)
        if location is None:
            continue
        tiles.append(tile)
    return tiles

if __name__ == "__main__":
    x = 1500
    y = 1100

    pygame.init()
    screen = pygame.display.set_mode((x, y), pygame.RESIZABLE)
    pygame.display.set_caption("Mahjong Py")
    clock = pygame.time.Clock()
    running = True

    board = create_full_board()
    tiles = generate_tile_set()

    tile_rects: dict[Tile, pygame.Rect] = {}

    image = get_tile()
    image_x = image.width / 2
    image_y = image.height / 2
    z_offset = -6

    for tile in tiles:
        location = board.get_location(tile)
        offset_x = round(location.x * image_x + location.z * z_offset)
        offset_y = round(location.y * image_y + location.z * z_offset)
        tile_rects[tile] = image.get_rect(topleft=(offset_x, offset_y))

    rects = list(tile_rects.values())
    bounding_box = rects[0].unionall(rects[1:])
    screen_rect = screen.get_rect()

    dx = screen_rect.centerx - bounding_box.centerx
    dy = screen_rect.centery - bounding_box.centery

    for rect in rects:
        rect.move_ip(dx,dy)

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        screen.fill((194, 11, 214))

        for tile, rect in tile_rects.items():
            screen.blit(image, rect)

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()
