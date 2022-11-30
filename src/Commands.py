##
## EPITECH PROJECT, 2022
## B-AIA-500-PAR-5-1-gomoku-mohamed-reda.ramdani
## File description:
## Commands
##

from Map import *

class Command_handler:
    def __init__(self):
        self.commands = []
        mp = Game_Map()
        mp.create_map(20)
    
    
    def Start_command(self):
        print("OK", flush=True)
        
    def End_command(self):
        print("End", flush=True)
        return 1
    
    def Turn_command(self, inp):
        self.mp.add_entity(1, int(inp[1].split(',')[0]), int(inp[1].split(',')[1]))

        
    def Begin_command(self, string):
        print(string, flush=True)
    
    def About_command(self):
        print("name = 'RatBot', version = '1.0', author = 'The R.A.T', country = 'Listenbourg'", flush=True)
    
    def Map_command(self):
        pass