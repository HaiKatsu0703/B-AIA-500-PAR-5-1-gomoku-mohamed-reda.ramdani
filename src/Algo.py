##
# EPITECH PROJECT, 2022
# B-AIA-500-PAR-5-1-gomoku-mohamed-reda.ramdani
# File description:
# Algo
##

import random
from src.DirectionEnum import *
from src.Map import *
from src.Algo_bigger_rules import *


class Algo:
    def __init__(self):
        self.axe_list_ennemy = list(range(4))
        self.axe_list_user = list(range(4))

    def check_perimeter_is_empty(self, mp: Game_Map, coord, range: int) -> bool:
        north_row = self.get_row_direction_status_two_reference(
            mp, coord, Direction.N, "X", " ")
        # print("north_row: ", north_row)
        if (north_row[0] < 3):
            return (False)
        ne_row = self.get_row_direction_status_two_reference(
            mp, coord, Direction.NE, "X", " ")
        # print("ne_row: ", ne_row)
        if (ne_row[0] < 3):
            return (False)
        nw_row = self.get_row_direction_status_two_reference(
            mp, coord, Direction.NW, "X", " ")
        # print("nw_row: ", nw_row)
        if (nw_row[0] < 3):
            return (False)
        east_row = self.get_row_direction_status_two_reference(
            mp, coord, Direction.E, "X", " ")
        # print("east_row: ", east_row)
        if (east_row[0] < 3):
            return (False)
        west_row = self.get_row_direction_status_two_reference(
            mp, coord, Direction.W, "X", " ")
        # print("west_row: ", west_row)
        if (west_row[0] < 3):
            return (False)
        south_row = self.get_row_direction_status_two_reference(
            mp, coord, Direction.S, "X", " ")
        # print("south_row: ", south_row)
        if (south_row[0] < 3):
            return (False)
        se_row = self.get_row_direction_status_two_reference(
            mp, coord, Direction.SE, "X", " ")
        # print("se_row: ", se_row)
        if (se_row[0] < 3):
            return (False)
        sw_row = self.get_row_direction_status_two_reference(
            mp, coord, Direction.SW, "X", " ")
        # print("sw_row: ", sw_row)
        if (sw_row[0] < 3):
            return (False)

        return (True)

    def get_new_coord_from_direction(self, map_size: int, init_coord: list[int], direction: Direction) -> list[int]:
        next_coord: list[int] = []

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
                while (mp.map[coord_begin[1]][coord_begin[0]] == wanted_char and coord_begin[1] >= 0 and coord_begin[0] < mp.map_size):
                    row_combo += 1
                    if (coord_begin[1] == 0 or coord_begin[0] == mp.map_size - 1):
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
                while (mp.map[coord_begin[1]][coord_begin[0]] == wanted_char and coord_begin[0] < mp.map_size):
                    row_combo += 1
                    if (coord_begin[0] == mp.map_size - 1):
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
                while (mp.map[coord_begin[1]][coord_begin[0]] == wanted_char and coord_begin[1] < mp.map_size):
                    row_combo += 1
                    if (coord_begin[1] == mp.map_size - 1):
                        break
                    coord_begin = self.get_new_coord_from_direction(
                        mp.map_size, coord_begin, direction)
            elif (direction == Direction.SE):
                while (mp.map[coord_begin[1]][coord_begin[0]] == wanted_char and coord_begin[1] < mp.map_size and coord_begin[0] < mp.map_size):
                    row_combo += 1
                    if (coord_begin[1] == mp.map_size - 1 or coord_begin[0] == mp.map_size - 1):
                        break
                    coord_begin = self.get_new_coord_from_direction(
                        mp.map_size, coord_begin, direction)
            elif (direction == Direction.SW):
                while (mp.map[coord_begin[1]][coord_begin[0]] == wanted_char and coord_begin[1] < mp.map_size and coord_begin[0] >= 0):
                    row_combo += 1
                    if (coord_begin[1] == mp.map_size - 1 or coord_begin[0] == 0):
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

    def get_row_direction_status_two_reference(self, mp: Game_Map, init_coord: list[int], direction: Direction, wanted_char: str, snd_wanted_char: str) -> list[int]:
        open_end: int = 0
        row_combo: int = 0
        coord_begin: list[int] = init_coord
        try:
            if (direction == Direction.N):
                while ((mp.map[coord_begin[1]][coord_begin[0]] == wanted_char or mp.map[coord_begin[1]][coord_begin[0]] == snd_wanted_char) and coord_begin[1] >= 0):
                    row_combo += 1
                    if (coord_begin[1] == 0):
                        break
                    coord_begin = self.get_new_coord_from_direction(
                        mp.map_size, coord_begin, direction)
            elif (direction == Direction.NE):
                while ((mp.map[coord_begin[1]][coord_begin[0]] == wanted_char or mp.map[coord_begin[1]][coord_begin[0]] == snd_wanted_char) and coord_begin[1] >= 0 and coord_begin[0] < mp.map_size):
                    row_combo += 1
                    if (coord_begin[1] == 0 or coord_begin[0] == mp.map_size - 1):
                        break
                    coord_begin = self.get_new_coord_from_direction(
                        mp.map_size, coord_begin, direction)
            elif (direction == Direction.NW):
                while ((mp.map[coord_begin[1]][coord_begin[0]] == wanted_char or mp.map[coord_begin[1]][coord_begin[0]] == snd_wanted_char) and coord_begin[1] >= 0 and coord_begin[0] >= 0):
                    row_combo += 1
                    if (coord_begin[1] == 0 or coord_begin[0] == 0):
                        break
                    coord_begin = self.get_new_coord_from_direction(
                        mp.map_size, coord_begin, direction)
            elif (direction == Direction.E):
                while ((mp.map[coord_begin[1]][coord_begin[0]] == wanted_char or mp.map[coord_begin[1]][coord_begin[0]] == snd_wanted_char) and coord_begin[0] < mp.map_size):
                    row_combo += 1
                    if (coord_begin[0] == mp.map_size - 1):
                        break
                    coord_begin = self.get_new_coord_from_direction(
                        mp.map_size, coord_begin, direction)
            elif (direction == Direction.W):
                while ((mp.map[coord_begin[1]][coord_begin[0]] == wanted_char or mp.map[coord_begin[1]][coord_begin[0]] == snd_wanted_char) and coord_begin[0] >= 0):
                    row_combo += 1
                    if (coord_begin[0] == 0):
                        break
                    coord_begin = self.get_new_coord_from_direction(
                        mp.map_size, coord_begin, direction)
            elif (direction == Direction.S):
                while ((mp.map[coord_begin[1]][coord_begin[0]] == wanted_char or mp.map[coord_begin[1]][coord_begin[0]] == snd_wanted_char) and coord_begin[1] < mp.map_size):
                    row_combo += 1
                    if (coord_begin[1] == mp.map_size - 1):
                        break
                    coord_begin = self.get_new_coord_from_direction(
                        mp.map_size, coord_begin, direction)
            elif (direction == Direction.SE):
                while ((mp.map[coord_begin[1]][coord_begin[0]] == wanted_char or mp.map[coord_begin[1]][coord_begin[0]] == snd_wanted_char) and coord_begin[1] < mp.map_size and coord_begin[0] < mp.map_size):
                    row_combo += 1
                    if (coord_begin[1] == mp.map_size - 1 or coord_begin[0] == mp.map_size - 1):
                        break
                    coord_begin = self.get_new_coord_from_direction(
                        mp.map_size, coord_begin, direction)
            elif (direction == Direction.SW):
                while ((mp.map[coord_begin[1]][coord_begin[0]] == wanted_char or mp.map[coord_begin[1]][coord_begin[0]] == snd_wanted_char) and coord_begin[1] < mp.map_size and coord_begin[0] >= 0):
                    row_combo += 1
                    if (coord_begin[1] == mp.map_size - 1 or coord_begin[0] == 0):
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

    def get_current_state(self, mp: Game_Map, coord: list[int], wanted_char: str):
        north_row = self.get_row_direction_status(
            mp, coord, Direction.N, wanted_char)
        ne_row = self.get_row_direction_status(
            mp, coord, Direction.NE, wanted_char)
        nw_row = self.get_row_direction_status(
            mp, coord, Direction.NW, wanted_char)
        east_row = self.get_row_direction_status(
            mp, coord, Direction.E, wanted_char)
        west_row = self.get_row_direction_status(
            mp, coord, Direction.W, wanted_char)
        south_row = self.get_row_direction_status(
            mp, coord, Direction.S, wanted_char)
        se_row = self.get_row_direction_status(
            mp, coord, Direction.SE, wanted_char)
        sw_row = self.get_row_direction_status(
            mp, coord, Direction.SW, wanted_char)

        # print("north_row: ", north_row)
        # print("ne_row: ", ne_row)
        # print("nw_row: ", nw_row)
        # print("east_row: ", east_row)
        # print("west_row: ", west_row)
        # print("south_row: ", south_row)
        # print("se_row: ", se_row)
        # print("sw_row: ", sw_row)
        # print("-----------------------------")

        if (wanted_char == "X"):
            self.axe_list_ennemy[0] = (east_row[0] + (west_row[0] - 1), east_row[1] + west_row[1], (west_row[1], east_row[1]))
            self.axe_list_ennemy[1] = (north_row[0] + (south_row[0] - 1), north_row[1] + south_row[1], (north_row[1], south_row[1]))
            self.axe_list_ennemy[2] = (nw_row[0] + (se_row[0] - 1), nw_row[1] + se_row[1], (nw_row[1], se_row[1]))
            self.axe_list_ennemy[3] = (ne_row[0] + (sw_row[0] - 1), ne_row[1] + sw_row[1], (ne_row[1], sw_row[1]))
        elif (wanted_char == "O"):
            self.axe_list_user[0] = (east_row[0] + (west_row[0] - 1), east_row[1] + west_row[1], (west_row[1], east_row[1]))
            self.axe_list_user[1] = (north_row[0] + (south_row[0] - 1), north_row[1] + south_row[1], (north_row[1], south_row[1]))
            self.axe_list_user[2] = (nw_row[0] + (se_row[0] - 1), nw_row[1] + se_row[1], (nw_row[1], se_row[1]))
            self.axe_list_user[3] = (ne_row[0] + (sw_row[0] - 1), ne_row[1] + sw_row[1], (ne_row[1], sw_row[1]))

        # print("horizontal_row: ", self.axe_list_ennemy[0])
        # print("vertical_row: ", self.axe_list_ennemy[1])
        # print("diag_NW_SE_row: ", self.axe_list_ennemy[2])
        # print("diag_NE_SW_row: ", self.axe_list_ennemy[3])
        # print("-----------------------------")
        # print("AXE_LIST_USER horizontal_row: ", self.axe_list_user[0])
        # print("AXE_LIST_USER vertical_row: ", self.axe_list_user[1])
        # print("AXE_LIST_USER diag_NW_SE_row: ", self.axe_list_user[2])
        # print("AXE_LIST_USER diag_NE_SW_row: ", self.axe_list_user[3])

    def check_defense_third_rule(self, actual_value: list[int, int]) -> list[int, int]:
        res_value: int = actual_value[0]
        res_axe: int = 0

        if (actual_value[0] > 60):
            return (actual_value)

        for i in range(len(self.axe_list_ennemy)):
            if (self.axe_list_ennemy[i][0] >= 2 and self.axe_list_ennemy[i][1] == 2):
                res_value = 55 if (self.axe_list_ennemy[i][0] == 2) else 60
                res_axe = i
                if (res_value == 60):
                    return (res_value, res_axe)

        return (res_value, res_axe)

    def defense_third_rule(self, mp: Game_Map, coord: list[int], direction: int):
        final_coord = (0, 0)
        # print("defense_third_rule")
        if (direction == 1):
            final_coord = (
                coord[0], coord[1] - self.get_row_direction_status(mp, coord, Direction.N, 'X')[0])
        elif (direction == 0):
            final_coord = (
                coord[0] - self.get_row_direction_status(mp, coord, Direction.W, 'X')[0], coord[1])
        elif (direction == 2):
            se_row = self.get_row_direction_status(
                mp, coord, Direction.SE, 'X')[0]
            final_coord = (coord[0] + se_row, coord[1] + se_row)
        elif (direction == 3):
            sw_row = self.get_row_direction_status(
                mp, coord, Direction.SW, 'X')[0]
            final_coord = (coord[0] - sw_row, coord[1] + sw_row)
        else:
            raise Exception("The given direction is not valid")
        mp.add_entity(2, final_coord[0], final_coord[1])
        print(str(final_coord[0]) + "," + str(final_coord[1]), flush=True)

    def check_defense_fourth_rule(self, actual_value: list[int, int]) -> list[int, int]:
        res_value: int = actual_value[0]
        res_axe: int = 0

        if (actual_value[0] > 50):
            return (actual_value)
        for i in range(len(self.axe_list_ennemy)):
            if ((self.axe_list_ennemy[i][0] == 3 or self.axe_list_ennemy[i][0] == 2) and self.axe_list_ennemy[i][1] == 1):
                res_value = 50 if (self.axe_list_ennemy[i][0] == 3) else 45
                if (res_value == 50):
                    return (res_value, i)
                res_axe = i
        return (res_value, res_axe)

    def defense_fourth_rule(self, mp: Game_Map, coord: list[int], direction: int):
        final_coord = (0, 0)
        tmp_size = 0
        # print("defense_fourth_rule")
        if (direction == 1):
            if (self.axe_list_ennemy[1][2][0] == 1):
                final_coord = (
                    coord[0], coord[1] - self.get_row_direction_status(mp, coord, Direction.N, 'X')[0])
            elif (self.axe_list_ennemy[1][2][1] == 1):
                final_coord = (
                    coord[0], coord[1] + self.get_row_direction_status(mp, coord, Direction.S, 'X')[0])
        elif (direction == 0):
            if (self.axe_list_ennemy[0][2][0] == 1):
                final_coord = (
                    coord[0] - self.get_row_direction_status(mp, coord, Direction.W, 'X')[0], coord[1])
            elif (self.axe_list_ennemy[0][2][1] == 1):
                final_coord = (
                    coord[0] + self.get_row_direction_status(mp, coord, Direction.E, 'X')[0], coord[1])
        elif (direction == 2):
            if (self.axe_list_ennemy[2][2][0] == 1):
                tmp_size = self.get_row_direction_status(
                    mp, coord, Direction.NW, 'X')[0]
                final_coord = (coord[0] - tmp_size,
                               coord[1] - tmp_size)
            elif (self.axe_list_ennemy[2][2][1] == 1):
                tmp_size = self.get_row_direction_status(
                    mp, coord, Direction.SE, 'X')[0]
                final_coord = (coord[0] + tmp_size,
                               coord[1] + tmp_size)
        elif (direction == 3):
            if (self.axe_list_ennemy[3][2][0] == 1):
                tmp_size = self.get_row_direction_status(
                    mp, coord, Direction.NE, 'X')[0]
                final_coord = (coord[0] + tmp_size,
                               coord[1] - tmp_size)
            elif (self.axe_list_ennemy[3][2][1] == 1):
                tmp_size = self.get_row_direction_status(
                    mp, coord, Direction.SW, 'X')[0]
                final_coord = (coord[0] - tmp_size,
                               coord[1] + tmp_size)
        else:
            raise Exception("The given direction is not valid")
        mp.add_entity(2, final_coord[0], final_coord[1])
        print(str(final_coord[0]) + "," + str(final_coord[1]), flush=True)

    def check_lowest_defense_rule(self, mp: Game_Map, coord: list[int], actual_value: list[int, int]) -> list[int, int]:
        if (actual_value[0] > 40):
            return (actual_value)
        if (self.check_perimeter_is_empty(mp, coord, 3) == True):
            return (40, 0)
        return (actual_value)

    def lowest_defense_rule(self, mp: Game_Map, coord: list[int]):
        # reference to the Direction enum
        choosed_open_end = random.randint(0, 7)
        final_coord = (0, 0)

        # print("lowest_defense_rule")
        if (choosed_open_end == 0):
            final_coord = (coord[0], coord[1] - 1)
        if (choosed_open_end == 1):
            final_coord = (coord[0] + 1, coord[1] - 1)
        if (choosed_open_end == 2):
            final_coord = (coord[0] - 1, coord[1] - 1)
        if (choosed_open_end == 3):
            final_coord = (coord[0] - 1, coord[1])
        if (choosed_open_end == 4):
            final_coord = (coord[0] + 1, coord[1])
        if (choosed_open_end == 5):
            final_coord = (coord[0], coord[1] + 1)
        if (choosed_open_end == 6):
            final_coord = (coord[0] + 1, coord[1] + 1)
        if (choosed_open_end == 7):
            final_coord = (coord[0] - 1, coord[1] + 1)
        if (mp.check_empty(final_coord[0], final_coord[1]) == 1):
            self.lowest_defense_rule(mp, coord)
        mp.add_entity(2, final_coord[0], final_coord[1])
        print(str(final_coord[0]) + "," + str(final_coord[1]), flush=True)


    def check_attack_first_rule(self, actual_value: list[int, int]) -> list[int, int]:
        if (actual_value[0] >= 110):
            return (actual_value)
        for i in range(len(self.axe_list_user)):
            if (self.axe_list_user[i][0] == 4 and self.axe_list_user[i][1] == 2):
                return (110, i)
        return (actual_value)


    def attack_first_rule(self, mp: Game_Map, coord: list[int], direction: int):
        final_coord = (0, 0)
        # print("attack_first_rule")
        if (direction == 0):
            final_coord = (coord[0] - self.get_row_direction_status(mp, coord, Direction.W, 'O')[0], coord[1])
        elif (direction == 1):
            final_coord = (coord[0], coord[1] - self.get_row_direction_status(mp, coord, Direction.N, 'O')[0])
        elif (direction == 2):
            se_row = self.get_row_direction_status(mp, coord, Direction.SE, 'O')[0]
            final_coord = (coord[0] + se_row, coord[1] + se_row)
        elif (direction == 3):
            sw_row = self.get_row_direction_status(mp, coord, Direction.SW, 'O')[0]
            final_coord = (coord[0] - sw_row, coord[1] + sw_row)
        else:
            raise Exception("The given direction is not valid")
        mp.add_entity(2, final_coord[0], final_coord[1])
        print(str(final_coord[0]) + "," + str(final_coord[1]), flush=True)


    def check_attack_third_rule(self, actual_value: list[int, int]) -> list[int, int]:
        if (actual_value[0] >= 110):
            return (actual_value)
        for i in range(len(self.axe_list_user)):
            if (self.axe_list_user[i][0] == 4 and self.axe_list_user[i][1] == 1):
                return (130, i)
        return (actual_value)


    def attack_third_rule(self, mp: Game_Map, coord: list[int], direction: int):
        final_coord = (0, 0)
        tmp_size = 0
        # print("attack_third_rule")
        if (direction == 0):
            if (self.axe_list_user[0][2][0] == 1):
                final_coord = (coord[0] - self.get_row_direction_status(mp, coord, Direction.W, 'O')[0], coord[1])
            elif (self.axe_list_user[0][2][1] == 1):
                final_coord = (coord[0] + self.get_row_direction_status(mp, coord, Direction.E, 'O')[0], coord[1])
        elif (direction == 1):
            if (self.axe_list_user[1][2][0] == 1):
                final_coord = (coord[0], coord[1] - self.get_row_direction_status(mp, coord, Direction.N, 'O')[0])
            elif (self.axe_list_user[1][2][1] == 1):
                final_coord = (coord[0], coord[1] + self.get_row_direction_status(mp, coord, Direction.S, 'O')[0])
        elif (direction == 2):
            if (self.axe_list_user[2][2][0] == 1):
                tmp_size = self.get_row_direction_status(mp, coord, Direction.NW, 'O')[0]
                final_coord = (coord[0] - tmp_size, coord[1] - tmp_size)
            elif (self.axe_list_user[2][2][1] == 1):
                tmp_size = self.get_row_direction_status(mp, coord, Direction.SE, 'O')[0]
                final_coord = (coord[0] + tmp_size, coord[1] + tmp_size)
        elif (direction == 3):
            if (self.axe_list_user[3][2][0] == 1):
                tmp_size = self.get_row_direction_status(mp, coord, Direction.NE, 'O')[0]
                final_coord = (coord[0] + tmp_size, coord[1] - tmp_size)
            elif (self.axe_list_user[3][2][1] == 1):
                tmp_size = self.get_row_direction_status(mp, coord, Direction.SW, 'O')[0]
                final_coord = (coord[0] - tmp_size, coord[1] + tmp_size)
        else:
            raise Exception("The given direction is not valid")
        mp.add_entity(2, final_coord[0], final_coord[1])
        print(str(final_coord[0]) + "," + str(final_coord[1]), flush=True)


    def check_perimeter_is_empty_for_user(self, mp: Game_Map, coord, range: int) -> bool:
        north_row = self.get_row_direction_status_two_reference(
            mp, coord, Direction.N, "O", " ")
        # print("north_row: ", north_row)
        if (north_row[0] < 3):
            return (False)
        ne_row = self.get_row_direction_status_two_reference(
            mp, coord, Direction.NE, "O", " ")
        # print("ne_row: ", ne_row)
        if (ne_row[0] < 3):
            return (False)
        nw_row = self.get_row_direction_status_two_reference(
            mp, coord, Direction.NW, "O", " ")
        # print("nw_row: ", nw_row)
        if (nw_row[0] < 3):
            return (False)
        east_row = self.get_row_direction_status_two_reference(
            mp, coord, Direction.E, "O", " ")
        # print("east_row: ", east_row)
        if (east_row[0] < 3):
            return (False)
        west_row = self.get_row_direction_status_two_reference(
            mp, coord, Direction.W, "O", " ")
        # print("west_row: ", west_row)
        if (west_row[0] < 3):
            return (False)
        south_row = self.get_row_direction_status_two_reference(
            mp, coord, Direction.S, "O", " ")
        # print("south_row: ", south_row)
        if (south_row[0] < 3):
            return (False)
        se_row = self.get_row_direction_status_two_reference(
            mp, coord, Direction.SE, "O", " ")
        # print("se_row: ", se_row)
        if (se_row[0] < 3):
            return (False)
        sw_row = self.get_row_direction_status_two_reference(
            mp, coord, Direction.SW, "O", " ")
        # print("sw_row: ", sw_row)
        if (sw_row[0] < 3):
            return (False)
        return (True)


    def check_attack_fourth_rule(self, mp: Game_Map, coord: list[int], actual_value: list[int, int]) -> list[int, int]:
        if (actual_value[0] >= 65):
            return (actual_value)
        for i in range(len(self.axe_list_user)):
            if ((self.axe_list_user[i][0] == 3 and self.axe_list_user[i][1] == 2)
                and (self.check_perimeter_is_empty_for_user(mp, coord, 2) == True)):
                return (65, i)
        return (actual_value)


    def attack_fourth_rule(self, mp: Game_Map, coord: list[int], direction: int):
        final_coord = (0, 0)
        tmp_size = 0
        # print("attack_fourth_rule")
        if (direction == 1):
            if (self.axe_list_user[1][2][0] == 1):
                final_coord = (coord[0], coord[1] - self.get_row_direction_status(mp, coord, Direction.N, 'O')[0])
            elif (self.axe_list_user[1][2][1] == 1):
                final_coord = (coord[0], coord[1] + self.get_row_direction_status(mp, coord, Direction.S, 'O')[0])
        elif (direction == 0):
            if (self.axe_list_user[0][2][0] == 1):
                final_coord = (coord[0] - self.get_row_direction_status(mp, coord, Direction.W, 'O')[0], coord[1])
            elif (self.axe_list_user[0][2][1] == 1):
                final_coord = (coord[0] + self.get_row_direction_status(mp, coord, Direction.E, 'O')[0], coord[1])
        elif (direction == 2):
            if (self.axe_list_user[2][2][0] == 1):
                tmp_size = self.get_row_direction_status(mp, coord, Direction.NW, 'O')[0]
                final_coord = (coord[0] - tmp_size, coord[1] - tmp_size)
            elif (self.axe_list_user[2][2][1] == 1):
                tmp_size = self.get_row_direction_status(mp, coord, Direction.SE, 'O')[0]
                final_coord = (coord[0] + tmp_size, coord[1] + tmp_size)
        elif (direction == 3):
            if (self.axe_list_user[3][2][0] == 1):
                tmp_size = self.get_row_direction_status(mp, coord, Direction.NE, 'O')[0]
                final_coord = (coord[0] + tmp_size, coord[1] - tmp_size)
            elif (self.axe_list_user[3][2][1] == 1):
                tmp_size = self.get_row_direction_status(mp, coord, Direction.SW, 'O')[0]
                final_coord = (coord[0] - tmp_size, coord[1] + tmp_size)
        else:
            raise Exception("The given direction is not valid")
        mp.add_entity(2, final_coord[0], final_coord[1])
        print(str(final_coord[0]) + "," + str(final_coord[1]), flush=True)


    def move(self, mp: Game_Map):
        string = ""
        # x = 0
        # y = 0
        x1 = 0
        y1 = 0
        # static variable python
        curr_value = (0, 0)
        while 1:
            # x = random.randint(1, mp.map_size - 1)
            # y = random.randint(1, mp.map_size - 1)
            x1 = random.randint(1, mp.map_size - 1)
            y1 = random.randint(1, mp.map_size - 1)
            if mp.check_empty(x1, y1) == 0:
                break
            # if mp.check_empty(x, y) == 0:
                # break
        # print("IA MOVE=", x, y)
        if (len(mp.log_actions) == 0):
            mp.add_entity(2, x1, y1)
            print(str(x1) + "," + str(y1), flush=True)
            return
        elif (len(mp.log_actions) >= 1):
            # print("length of map: ", len(mp.log_actions))
            # print("log actions: ", mp.log_actions)
            # print("log actions length: ", len(mp.log_actions))
            # print("log actions last: ",
            #   mp.log_actions[len(mp.log_actions) - 2])
            id_last_action_ennemy = len(mp.log_actions) - 2 if (
                mp.log_actions[len(mp.log_actions) - 2][0] == 1) else len(mp.log_actions) - 1
            last_action_ennemy = (
                mp.log_actions[id_last_action_ennemy][1], mp.log_actions[id_last_action_ennemy][2])
            self.get_current_state(
                mp, last_action_ennemy, "X")

            id_last_action_user = len(mp.log_actions) - 1 if (
                mp.log_actions[len(mp.log_actions) - 2][0] == 1) else len(mp.log_actions) - 2
            last_action_user = (mp.log_actions[id_last_action_user][1], mp.log_actions[id_last_action_user][2])
            self.get_current_state(mp, last_action_user, "O")

            if fourth_third_bigger_rules(mp) == "Found":
                # print("move ashwin")
                return
            curr_value = self.check_attack_first_rule(curr_value)
            curr_value = self.check_attack_third_rule(curr_value)
            if (curr_value[0] >= 110):
                if (curr_value[0] == 110):
                        self.attack_first_rule(mp, last_action_user, curr_value[1])
                if (curr_value[0] == 130):
                    self.attack_third_rule(mp, last_action_user, curr_value[1])
                return
            curr_value = self.check_attack_fourth_rule(mp, last_action_user, curr_value)
            curr_value = self.check_defense_third_rule(curr_value)
            curr_value = self.check_defense_fourth_rule(curr_value)
            curr_value = self.check_lowest_defense_rule(
                mp, last_action_ennemy, curr_value)


            if (curr_value[0] == 55 or curr_value[0] == 60):
                self.defense_third_rule(
                    mp, last_action_ennemy, curr_value[1])
            elif (curr_value[0] == 50 or curr_value[0] == 45):
                self.defense_fourth_rule(
                    mp, last_action_ennemy, curr_value[1])
            elif (curr_value[0] == 40):
                self.lowest_defense_rule(
                    mp, last_action_ennemy)
            elif (curr_value[0] == 65):
                self.attack_fourth_rule(mp, last_action_user, curr_value[1])
            else:
                # print("random move")
                mp.add_entity(2, x1, y1)
                print(str(x1) + "," + str(y1), flush=True)

        # mp.add_entity(2, x, y)
        # string = str(x) + "," + str(y)
        # print(string, flush=True)

    # TO SEE WITH ASH
    #def check_attack_second_rule(self, actual_value: list[int, int]) -> list[int, int]:
    #    if (actual_value[0] >= 110):
    #        return (actual_value)
    #    for i in range(len(self.axe_list_user)):
    #        if (self.axe_list_user[i][0] == 2 and self.axe_list_user[i][1] == 1):
    #            return (110, i)
    #        return (actual_value)
    #
    #
    #def attack_second_rule(self, mp: Game_Map, coord: list[int], direction: int):
