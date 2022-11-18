#!/usr/bin/env python3
##
## EPITECH PROJECT, 2022
## Gomoku
## File description:
## main
##

def move(len_w, len_h):
    string = ""
    coord_x = 10
    coord_y = 10
    string = str(coord_x) + "," + str(coord_y)
    return string


def main():
    len_w = 20
    len_l = 20
    turn = ""
     
    while True:
        try:
            inp = input().split()
        except ValueError:
            print("unsupported size or other error")
            continue

        if inp[0] == "START":
            print("OK", flush=True)
        elif inp[0] == "END":
            print("END", flush=True)
            break
        elif inp[0] == "TURN":
            #turn = move(len_w, len_h)
            # Joue bien la première position lorsque c'est en dure
            print("10,10", flush=True)
        elif inp[0] == "BEGIN":
            #turn = move(len_w, len_h)
            print("10,10", flush=True)
    return 0


if (__name__ == "__main__"):
    main()