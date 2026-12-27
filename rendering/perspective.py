"""Define the viewing directions for the Mahjong board."""

from enum import Enum


class PerspectiveType(Enum):
    """Store horizontal and vertical flip flags for each view."""

    BOTTOM_RIGHT = (False, False)
    TOP_RIGHT = (False, True)
    TOP_LEFT = (True, True)
    BOTTOM_LEFT = (True, False)


class Perspective:
    """Track the current viewing direction."""

    def __init__(self, perspective_type: PerspectiveType):
        """Start with the supplied viewing direction."""
        self.type = perspective_type

    def next(self):
        """Advance to the next view, wrapping after the last one."""
        perspectives = list(PerspectiveType)
        index = perspectives.index(self.type)
        self.type = perspectives[(index + 1) % len(perspectives)]
