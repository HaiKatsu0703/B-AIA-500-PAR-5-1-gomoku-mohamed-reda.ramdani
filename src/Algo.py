##
# EPITECH PROJECT, 2022
# B-AIA-500-PAR-5-1-gomoku-mohamed-reda.ramdani
# File description:
# Algo
##

import random
from DirectionEnum import *
from Map import *


class Algo:
    def __init__(self):
        test = []

    def get_new_coord_from_direction(self, map_size: int, init_coord: list[int], direction: Direction) -> list[int]:
        next_coord: list[int] = []
        test = False

        try:
            if (((direction == Direction.NW or direction == Direction.N or direction == Direction.NW) and init_coord[1] == 0)
                    or ((direction == Direction.S or direction == Direction.SE or direction == Direction.SW) and init_coord[1] == map_size)
                    or ((direction == Direction.E or direction == Direction.NE or direction == Direction.SE) and init_coord[0] == map_size)
                    or ((direction == Direction.W or direction == Direction.NW or direction == Direction.SW) and init_coord[0] == 0)):
                raise Exception("You can't scope out of the board limit")
            if (direction == Direction.N):
                next_coord = (init_coord[0], init_coord[1] - 1)
            elif (direction == Direction.NE):
                next_coord = (init_coord[0] + 1, init_coord[1] - 1)
            elif (direction == Direction.NW):
                next_coord = (init_coord[0] - 1, init_coord[1] - 1)
            elif (direction == Direction.E):
                next_coord = (init_coord[0] + 1, init_coord[1])
            elif (direction == Direction.W):
                next_coord = (init_coord[0] - 1, init_coord[1])
            elif (direction == Direction.S):
                next_coord = (init_coord[0], init_coord[1] + 1)
            elif (direction == Direction.SE):
                next_coord = (init_coord[0] + 1, init_coord[1] + 1)
            elif (direction == Direction.SW):
                next_coord = (init_coord[0] - 1, init_coord[1] + 1)
            else:
                raise Exception("The given direction is not valid")
        except Exception as error:
            print(error.args)
        return (next_coord)

    def get_row_direction_status(self, mp: Game_Map, init_coord: list[int], direction: Direction, wanted_char: str) -> list[int]:
        open_end: int = 0
        row_combo: int = 0
        coord_begin: list[int] = init_coord

        try:
            if (direction == Direction.N):
                while (mp.map[coord_begin[1]][coord_begin[0]] == wanted_char and coord_begin[1] >= 0):
                    row_combo += 1
                    if (coord_begin[1] == 0):
                        break
                    coord_begin = self.get_new_coord_from_direction(
                        mp.map_size, coord_begin, direction)
            elif (direction == Direction.NE):
                while (mp.map[coord_begin[1]][coord_begin[0]] == wanted_char and coord_begin[1] >= 0 and coord_begin[0] <= mp.map_size):
                    row_combo += 1
                    if (coord_begin[1] == 0 or coord_begin[0] == mp.map_size):
                        break
                    coord_begin = self.get_new_coord_from_direction(
                        mp.map_size, coord_begin, direction)
            elif (direction == Direction.NW):
                while (mp.map[coord_begin[1]][coord_begin[0]] == wanted_char and coord_begin[1] >= 0 and coord_begin[0] >= 0):
                    row_combo += 1
                    if (coord_begin[1] == 0 or coord_begin[0] == 0):
                        break
                    coord_begin = self.get_new_coord_from_direction(
                        mp.map_size, coord_begin, direction)
            elif (direction == Direction.E):
                while (mp.map[coord_begin[1]][coord_begin[0]] == wanted_char and coord_begin[0] <= mp.map_size):
                    row_combo += 1
                    if (coord_begin[0] == mp.map_size):
                        break
                    coord_begin = self.get_new_coord_from_direction(
                        mp.map_size, coord_begin, direction)
            elif (direction == Direction.W):
                while (mp.map[coord_begin[1]][coord_begin[0]] == wanted_char and coord_begin[0] >= 0):
                    row_combo += 1
                    if (coord_begin[0] == 0):
                        break
                    coord_begin = self.get_new_coord_from_direction(
                        mp.map_size, coord_begin, direction)
            elif (direction == Direction.S):
                while (mp.map[coord_begin[1]][coord_begin[0]] == wanted_char and coord_begin[1] <= mp.map_size):
                    row_combo += 1
                    if (coord_begin[1] == mp.map_size):
                        break
                    coord_begin = self.get_new_coord_from_direction(
                        mp.map_size, coord_begin, direction)
            elif (direction == Direction.SE):
                while (mp.map[coord_begin[1]][coord_begin[0]] == wanted_char and coord_begin[1] <= mp.map_size and coord_begin[0] <= mp.map_size):
                    row_combo += 1
                    if (coord_begin[1] == mp.map_size or coord_begin[0] == mp.map_size):
                        break
                    coord_begin = self.get_new_coord_from_direction(
                        mp.map_size, coord_begin, direction)
            elif (direction == Direction.SW):
                while (mp.map[coord_begin[1]][coord_begin[0]] == wanted_char and coord_begin[1] <= mp.map_size and coord_begin[0] >= 0):
                    row_combo += 1
                    if (coord_begin[1] == mp.map_size or coord_begin[0] == 0):
                        break
                    coord_begin = self.get_new_coord_from_direction(
                        mp.map_size, coord_begin, direction)
            else:
                raise Exception("The given direction is not valid")
        except Exception as error:
            print(error.args)

        if (mp.map[coord_begin[1]][coord_begin[0]] == ' '):
            open_end = 1
        return ((row_combo, open_end))

    def defense_third_rule(self, mp: Game_Map, coord: list[int]):
        print("coord: ", coord)
        north_row = self.get_row_direction_status(mp, coord, Direction.N, "X")
        ne_row = self.get_row_direction_status(mp, coord, Direction.NE, "X")
        nw_row = self.get_row_direction_status(mp, coord, Direction.NW, "X")
        east_row = self.get_row_direction_status(mp, coord, Direction.E, "X")
        west_row = self.get_row_direction_status(mp, coord, Direction.W, "X")
        south_row = self.get_row_direction_status(mp, coord, Direction.S, "X")
        se_row = self.get_row_direction_status(mp, coord, Direction.SE, "X")
        sw_row = self.get_row_direction_status(mp, coord, Direction.SW, "X")

        horizontal_row = (east_row[0] + (west_row[0] - 1), east_row[1] + west_row[1])
        vertical_row = (north_row[0] + (south_row[0] - 1),
                        north_row[1] + south_row[1])
        diag_NW_SE_row = (nw_row[0] + (se_row[0] - 1), nw_row[1] + se_row[1])
        diag_NE_SW_row = (ne_row[0] + (sw_row[0] - 1), ne_row[1] + sw_row[1])

        print("horizontal_row: ", horizontal_row)
        print("vertical_row: ", vertical_row)
        print("diag_NW_SE_row: ", diag_NW_SE_row)
        print("diag_NE_SW_row: ", diag_NE_SW_row)

    def move(self, mp: Game_Map):
        string = ""
        x = 0
        y = 0
        while 1:
            x = random.randint(1, mp.map_size - 1)
            y = random.randint(1, mp.map_size - 1)
            if mp.check_empty(x, y) == 0:
                break
        # print("IA MOVE=", x, y)
        print("length of map: ", len(mp.log_actions))
        self.defense_third_rule(mp, (mp.log_actions[len(
            mp.log_actions) - 1][1], mp.log_actions[len(mp.log_actions) - 1][2]))
        mp.add_entity(2, x, y)
        string = str(x) + "," + str(y)
        print(string, flush=True)
