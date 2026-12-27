"""Load SVG tile artwork as Pygame surfaces."""

from io import BytesIO
from pathlib import Path

import pygame
from cairosvg import svg2png


def load_svg(path: Path, size_x: int, size_y: int) -> pygame.Surface:
    """Render the SVG at the requested pixel size with alpha.

    Set a Pygame display mode before calling this function so the
    surface can be converted to the display format.
    """
    png = svg2png(
        bytestring=open(path).read().encode("utf8"),
        output_width=size_x,
        output_height=size_y,
    )
    return pygame.image.load(BytesIO(png)).convert_alpha()


def get_empty_tile_surface(image_x: int, image_y: int) -> pygame.Surface:
    """Return the blank tile and its shadow at the given size."""
    return load_svg(
        Path(__file__).resolve().parent.parent / "assets" / "empty_tile.svg",
        image_x,
        image_y,
    )
