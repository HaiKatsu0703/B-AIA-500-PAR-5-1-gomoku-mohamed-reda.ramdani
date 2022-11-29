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

def move(mp):
    string = ""
    x = 0
    y = 0

    while 1:
        x = random.randint(1, 19)
        y = random.randint(1, 19)
        if mp.check_empty(x, y) == 0:
            break;
    mp.add_entity(2, x, y)
    string = str(x) + "," + str(y)
    return string


def main():
    turn = ""
    mp = Game_Map()
    mp.create_map(20)

    while True:
        try:
            inp = input().split()
        except ValueError:
            print("unsupported size or other error")
            continue
        if inp[0] == "START":
            print("OK", flush=True)
        elif inp[0] == "END":
            print("OK", flush=True)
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
        #else:
        #    print("UNKNOWN", flush=True)
    return 0


if (__name__ == "__main__"):
    main()