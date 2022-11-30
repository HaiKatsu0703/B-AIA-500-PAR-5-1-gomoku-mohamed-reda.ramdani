#!/usr/bin/env python3
##
## EPITECH PROJECT, 2022
## Gomoku
## File description:
## main
##

import random
from Map import *
from Commands import *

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
    cm = Command_handler()

    while True:
        try:
            inp = input().split()
        except ValueError:
            print("unsupported size or other error")
            continue
        
        try:
            if (inp[0].strip() == "END"):
                print("End", flush=True)
                break;
            print(inp[0].strip())
            cm.commands[inp[0].strip()](inp)
        except KeyError:
            print("UNKNOWN", flush=True)
    return 0


if (__name__ == "__main__"):
    main()