##
## EPITECH PROJECT, 2022
## B-AIA-500-PAR-5-1-gomoku-mohamed-reda.ramdani
## File description:
## Commands
##

import sys
from src.Map import *
from src.Algo import *

class Command_handler:
    def __init__(self):
        self.mp = Game_Map()
        self.algo = Algo()
        self.commands = {
            "START": self.Start_command,
            "TURN": self.Turn_command,
            "BEGIN": self.Begin_command,
            "ABOUT": self.About_command,
            "BOARD": self.Board_command,
            "INFO": self.Info_command,
            "MAP": self.Map_command,
        }

    def Start_command(self, argv):
        if len(argv) > 1 and (int(argv[1]) >= 5 and int(argv[1]) <= 20):
            self.mp.create_map(int(argv[1]))
            print("OK", flush=True)
            return
        elif len(argv) == 1:
            self.mp.create_map(20)
            print("OK", flush=True)
            return
        print("Size must be between 5 and 20", flush=True)
        exit(84)

    def Turn_command(self, argv):
        if argv[1].find(',') == False or len(argv) != 2:
            print("ERROR", flush=True)
            return 1
        if (argv[1].split(',')[0].isnumeric() == False or argv[1].split(',')[1].isnumeric() == False):
            print("ERROR", flush=True)
            return 1

        x = int(argv[1].split(',')[0])
        y = int(argv[1].split(',')[1])
        
        if x > self.mp.map_size or y >= self.mp.map_size or x < 0 or y < 0:
            print("ERROR", flush=True)
            return 1

        if self.mp.check_empty(x, y) == 0:
            self.mp.add_entity(1, x, y)
            self.algo.move(self.mp)
        else:
            print("ERROR", flush=True)
            return 1

    def Begin_command(self, argv):
        self.algo.move(self.mp)

    def About_command(self, argv):
        print("name = 'RatBot', version = '1.0', author = 'The R.A.T', country = 'Listenbourg'", flush=True)

    def Board_command(self, argv):
        for i in range (len(self.mp.log_actions)):
            print(str(self.mp.log_actions[i][1]) + "," + str(self.mp.log_actions[i][2]) + "," + str(self.mp.log_actions[i][0]))
        print("DONE")

    def Info_command(self, argv):
        pass

    def Map_command(self, argv):
        self.mp.print_map()