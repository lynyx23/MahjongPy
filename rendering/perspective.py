from enum import Enum


class PerspectiveType(Enum):
    BOTTOM_RIGHT = (False, False)
    TOP_RIGHT = (False, True)
    TOP_LEFT = (True, True)
    BOTTOM_LEFT = (True, False)


class Perspective:
    def __init__(self, perspective_type: PerspectiveType):
        self.type = perspective_type

    def next(self):
        perspectives = list(PerspectiveType)
        index = perspectives.index(self.type)
        self.type = perspectives[(index + 1) % len(perspectives)]
