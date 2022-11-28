#!/usr/bin/env python3
##
## EPITECH PROJECT, 2022
## B-AIA-500-PAR-5-1-gomoku-mohamed-reda.ramdani
## File description:
## test
##

from Map import *

def main():
    mp = Game_Map()
    mp.create_map(20)
    
    mp.add_entity(1, 12, 1)
    mp.add_entity(1, 11, 5)
    mp.add_entity(1, 10, 9)
    mp.add_entity(2, 7, 5)
    mp.add_entity(2, 7, 13)
    mp.add_entity(1, 1, 10)
            
    mp.print_boudaries()
    mp.print_map()
    #mp.check_work_boundaries()
    #mp.print_log()
    #
    
    return 0

if (__name__ == "__main__"):
    main()