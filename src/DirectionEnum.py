from enum import Enum


class Direction(Enum):
    N = 1,
    NE = 2,
    NW = 3,
    E = 4,
    W = 5,
    S = 6,
    SE = 7,
    SW = 8,

class Axe(Enum):
    HORIZONTAL = 0,
    VERTICAL = 1,
    DIAG_NW_SE = 2,
    DIAG_NE_SW = 3,
