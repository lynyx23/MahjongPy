"""Define Mahjong tile categories and validate their face values."""

from dataclasses import dataclass
from enum import Enum


class TileCategory(Enum):
    """Enumerate the seven categories of Mahjong Solitaire tiles."""

    DOTS = "dots"
    BAMBOO = "bamboo"
    CHARACTERS = "characters"
    WIND = "wind"
    DRAGON = "dragon"
    FLOWER = "flower"
    SEASON = "season"


@dataclass(frozen=True)
class TileType:
    """Represent the face of a tile using its category and value."""

    category: TileCategory
    value: int | str

    def __post_init__(self):
        """Validate the category and its face values.

        Raise TypeError for an invalid category or value type and
        ValueError for an invalid face value.
        """
        if not isinstance(self.category, TileCategory):
            raise TypeError("Category must be of type TileCategory")

        if self.category in (
            TileCategory.DOTS,
            TileCategory.BAMBOO,
            TileCategory.CHARACTERS,
        ):
            if type(self.value) is not int:
                raise TypeError("Suited tiles require int values")
            if self.value < 1 or self.value > 9:
                raise ValueError("Suited tiles require values between 1 and 9")

        elif self.category == TileCategory.WIND:
            if type(self.value) is not str:
                raise TypeError("Wind tiles require string values")
            if self.value not in ("north", "south", "east", "west"):
                raise ValueError("Invalid wind value")

        elif self.category == TileCategory.DRAGON:
            if type(self.value) is not str:
                raise TypeError("Dragon tiles require string values")
            if self.value not in ("red", "green", "white"):
                raise ValueError("Invalid dragon value")

        elif self.category == TileCategory.FLOWER:
            if type(self.value) is not int:
                raise TypeError("Flower tiles require string values")
            if self.value < 1 or self.value > 4:
                raise ValueError("Flower tiles require values between 1 and 4")

        elif self.category == TileCategory.SEASON:
            if type(self.value) is not str:
                raise TypeError("Season tiles require string values")
            if self.value not in ("spring", "summer", "autumn", "winter"):
                raise ValueError("Invalid season value")
