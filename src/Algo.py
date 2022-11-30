##
## EPITECH PROJECT, 2022
## B-AIA-500-PAR-5-1-gomoku-mohamed-reda.ramdani
## File description:
## Algo
##

import random

class Algo:
    def __init__(self):
        test = []


    def move(self, mp):
        string = ""
        x = 0
        y = 0
        while 1:
            x = random.randint(1, mp.map_size - 1)
            y = random.randint(1, mp.map_size - 1)
            if mp.check_empty(x, y) == 0:
                break;
        #print("IA MOVE=", x, y)
        mp.add_entity(2, x, y)
        string = str(x) + "," + str(y)
        print(string, flush=True)