"""Define a small layout for testing coverage and horizontal blocking.

SMALL_LAYOUT contains eight base locations in two rows of four and two
upper locations offset by half a tile along both axes. Each tile
occupies a 2 by 2 footprint, with z identifying its layer.

Use ten explicitly chosen tiles with this layout instead of the full
set.
"""

from models.layout import Layout
from models.location import Location

SMALL_LAYOUT = Layout(
    name="small",
    locations=(
        Location(0, 0, 0),
        Location(2, 0, 0),
        Location(4, 0, 0),
        Location(6, 0, 0),
        Location(0, 2, 0),
        Location(2, 2, 0),
        Location(4, 2, 0),
        Location(6, 2, 0),
        Location(1, 1, 1),
        Location(3, 1, 1),
    ),
)
