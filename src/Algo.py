##
# EPITECH PROJECT, 2022
# B-AIA-500-PAR-5-1-gomoku-mohamed-reda.ramdani
# File description:
# Algo
##

import random
from DirectionEnum import *


class Algo:
    def __init__(self):
        test = []

    def get_new_coord_from_direction(map_size: int, init_coord: list[int], direction: Direction) -> list[int]:
        try:
            next_coord: list[int] = []
            if ((direction <= Direction.NW and init_coord[1] == 0)
                or (direction >= Direction.S and init_coord[1] == map_size)
                or ((direction == Direction.E or direction == Direction.NE or direction == Direction.SE) and init_coord[0] == map_size)
                    or ((direction == Direction.W or direction == Direction.NW or direction == Direction.SW) and init_coord[0] == 0)):
                raise Exception("You can't scope out of the board limit")
            match direction:
                case Direction.N:
                    next_coord = (init_coord[0], init_coord[1] - 1)
                case Direction.NE:
                    next_coord = (init_coord[0] + 1, init_coord[1] - 1)
                case Direction.NW:
                    next_coord = (init_coord[0] - 1, init_coord[1] - 1)
                case Direction.E:
                    next_coord = (init_coord[0] - 1, init_coord[1])
                case Direction.W:
                    next_coord = (init_coord[0] + 1, init_coord[1])
                case Direction.S:
                    next_coord = (init_coord[0], init_coord[1] + 1)
                case Direction.SE:
                    next_coord = (init_coord[0] + 1, init_coord[1] + 1)
                case Direction.SW:
                    next_coord = (init_coord[0] - 1, init_coord[1] + 1)
                case _:
                    raise Exception(
                        "The given direction do not exist.\nCheck the enum class Direction for more info.")
        except Exception as error:
            print(error.args)
        return (next_coord)



    def defense_third_rule(self, map, coord):
        return

    def move(self, mp):
        string = ""
        x = 0
        y = 0
        while 1:
            x = random.randint(1, mp.map_size - 1)
            y = random.randint(1, mp.map_size - 1)
            if mp.check_empty(x, y) == 0:
                break
        #print("IA MOVE=", x, y)
        mp.add_entity(2, x, y)
        string = str(x) + "," + str(y)
        print(string, flush=True)
