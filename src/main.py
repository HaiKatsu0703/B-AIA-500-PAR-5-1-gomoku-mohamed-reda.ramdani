#!/usr/bin/env python3
##
## EPITECH PROJECT, 2022
## Gomoku
## File description:
## main
##

def move(len_w, len_h, nb_turn):
    string = ""
    if nb_turn == 0:
        coord_x = 10
        coord_y = 10
    elif nb_turn == 1:
        coord_x = 15
        coord_y = 15
    string = str(coord_x) + "," + str(coord_y)
    return string


def main():
    len_w = 20
    len_h = 20
    turn = ""
    nb_turn = 0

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
            turn = move(len_w, len_h, nb_turn)
            nb_turn += 1
            # Joue bien les positions lorsque c'est en dure
            print(turn, flush=True)
        elif inp[0] == "BEGIN":
            turn = move(len_w, len_h, nb_turn)
            print(turn, flush=True)
    return 0


if (__name__ == "__main__"):
    main()