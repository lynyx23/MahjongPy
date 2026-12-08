"""Define the standard 144-position Turtle layout.

TURTLE_LAYOUT contains locations in a fixed order: base rows, side
extensions, and upper layers from bottom to top. Each tile occupies a
2 by 2 footprint, with z identifying its layer.
"""

from models.location import Location

# Helper tuple used for the bottom layer
# The first member of each tuple is the starting x coordinate
# and the second is the number of tiles that row should span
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

TURTLE_LAYOUT = (
    # Bottom layer tiles
    tuple(
        Location(start_x + 2 * column, 2 * row, 0)
        for row, (start_x, count) in enumerate(_BASE_ROWS)
        for column in range(count)
    )
    # In-between tiles of the bottom layer
    + (
        Location(0, 7, 0),
        Location(26, 7, 0),
        Location(28, 7, 0),
    )
    + tuple(
        Location(x, y, 1) for y in range(2, 14, 2) for x in range(8, 20, 2)
    )
    + tuple(
        Location(x, y, 2) for y in range(4, 12, 2) for x in range(10, 18, 2)
    )
    + tuple(
        Location(x, y, 3) for y in range(6, 10, 2) for x in range(12, 16, 2)
    )
    # The in-between tile of the top-most layer
    + (Location(13, 7, 4),)
)
