#!/usr/bin/env python3
##
## EPITECH PROJECT, 2022
## Gomoku
## File description:
## main
##

import random
from Map import *

def test_1(mp):
    last_x = mp.log_action[len(mp.log_action) - 1][2]
    last_y = mp.log_action[len(mp.log_action) - 1][2]

def print_board(mp):
    for i in range (len(mp.log_actions)):
        print(str(mp.log_actions[i][1]) + "," + str(mp.log_actions[i][2]) + "," + str(mp.log_actions[i][0]))
    print("DONE")


def move(mp):
    string = ""
    x = 0
    y = 0

    while 1:
        x = random.randint(1, mp.map_size)
        y = random.randint(1, mp.map_size)
        if mp.check_empty(x, y) == 0:
            break;
    mp.add_entity(2, x, y)
    string = str(x) + "," + str(y)
    return string

def main():
    turn = ""
    mp = Game_Map()

    while True:
        try:
            inp = input().split()
        except ValueError:
            print("unsupported size or other error")
            continue

        if inp[0] == "START":
            if len(inp) > 1 and (int(inp[1]) >= 5 and int(inp[1]) <= 20):
                mp.create_map(int(inp[1]))
            elif len(inp) == 1:
                mp.create_map(20)
            print("OK", flush=True)

        elif inp[0] == "END":
            print("END", flush=True)
            break
        elif inp[0] == "TURN":
            mp.add_entity(1, int(inp[1].split(',')[0]), int(inp[1].split(',')[1]))
            turn = move(mp)
            print(turn, flush=True)
        elif inp[0] == "BEGIN":
            turn = move(mp)
            print(turn, flush=True)
        elif inp[0] == "ABOUT":
            print("name = 'RatBot', version = '1.0', author = 'The R.A.T', country = 'Listenbourg'", flush=True)
        elif inp[0] == "MAP":
            mp.print_map()
        elif inp[0] == "BOARD":
            print_board(mp)
        #else:
        #    print("UNKNOWN", flush=True)
    return 0


if (__name__ == "__main__"):
    main()