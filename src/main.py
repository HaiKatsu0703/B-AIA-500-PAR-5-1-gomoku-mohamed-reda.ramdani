#!/usr/bin/env python3
##
## EPITECH PROJECT, 2022
## Gomoku
## File description:
## main
##

import random
from src.Map import *
from src.Commands import *

def main():
    cm = Command_handler()

    while True:
        try:
            inp = input().split()
            if (inp[0].strip() == "END"):
                print("End", flush=True)
                break
            cm.commands[inp[0].strip()](inp)
        except KeyError:
            print("UNKNOWN", flush=True)
        except EOFError:
            break
        except KeyboardInterrupt:
            break
    return 0


if (__name__ == "__main__"):
    main()