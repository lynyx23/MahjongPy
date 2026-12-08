"""Define the standard 144-position Turtle layout.

TURTLE_LAYOUT contains locations in a fixed order: base rows, side
extensions, and upper layers from bottom to top. Each tile occupies a
2 by 2 footprint, with z identifying its layer.
"""

from models.layout import Layout
from models.location import Location

# Each bottom-layer row stores its starting x coordinate and tile count.
_BASE_ROWS = (
    (2, 12),
    (6, 8),
    (4, 10),
    (2, 12),
    (2, 12),
    (4, 10),
    (6, 8),
    (2, 12),
)

TURTLE_LAYOUT = Layout(
    name="turtle",
    locations=(
        # Add bottom-layer tiles in row order.
        tuple(
            Location(start_x + 2 * column, 2 * row, 0)
            for row, (start_x, count) in enumerate(_BASE_ROWS)
            for column in range(count)
        )
        # Add side extensions offset by half a tile vertically.
        + (
            Location(0, 7, 0),
            Location(26, 7, 0),
            Location(28, 7, 0),
        )
        + tuple(
            Location(x, y, 1) for y in range(2, 14, 2) for x in range(8, 20, 2)
        )
        + tuple(
            Location(x, y, 2)
            for y in range(4, 12, 2)
            for x in range(10, 18, 2)
        )
        + tuple(
            Location(x, y, 3)
            for y in range(6, 10, 2)
            for x in range(12, 16, 2)
        )
        # Center the top tile between the anchors below it.
        + (Location(13, 7, 4),)
    ),
)
