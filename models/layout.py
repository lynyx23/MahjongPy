"""Describe named layouts independently of tile assignments."""

from dataclasses import dataclass, field

from models.location import Location


@dataclass(frozen=True)
class Layout:
    """Store named locations and their highest zero-based layer.

    Store the layout's name and ordered locations. Calculate max_height
    once from those locations, using -1 for an empty layout.
    """

    name: str
    locations: tuple[Location, ...]
    max_height: int = field(init=False)

    def __post_init__(self):
        """Calculate the highest layer from the layout locations."""
        object.__setattr__(
            self,
            "max_height",
            max((location.z for location in self.locations), default=-1),
        )
