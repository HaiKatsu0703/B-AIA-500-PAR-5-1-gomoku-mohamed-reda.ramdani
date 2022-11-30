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

def main():
    cm = Command_handler()

    while True:
        try:
            inp = input().split()
        except EOFError:
            break
        except KeyboardInterrupt:
            break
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