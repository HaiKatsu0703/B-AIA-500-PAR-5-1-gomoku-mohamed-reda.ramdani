#!/usr/bin/env python3
##
## EPITECH PROJECT, 2022
## B-AIA-500-PAR-5-1-gomoku-mohamed-reda.ramdani
## File description:
## test
##

from Map import *
from Commands import *

def test_1(mp):
    last_x = mp.log_actions[len(mp.log_actions) - 1][1]
    last_y = mp.log_actions[len(mp.log_actions) - 1][2]
    count = []
    
    for i in range (4):
        count.append(0)

    for i in range (4):
        while 1:
            match i:
                case 0:
                    if mp.map[last_y - count[i]][last_x] == 'X':
                        count[i] += 1
                    else:
                        break
                case 1:
                    if mp.map[last_y][last_x + count[i]] == 'X':
                        count[i] += 1
                    else:
                        break
                case 2:
                    if mp.map[last_y + count[i]][last_x] == 'X':
                        count[i] += 1
                    else:
                        break
                case 3:
                    if mp.map[last_y][last_x - count[i]] == 'X':
                        count[i] += 1
                    else:
                        break

    final_pos = max(count)
    final_pos = count.index(final_pos)
    print(count)
    match final_pos:
        case 0:
            mp.map[last_y - count[final_pos]][last_x] = 'O'
        case 1:
            mp.map[last_y][last_x + count[final_pos]] = 'O'
        case 2:
            mp.map[last_y + count[final_pos]][last_x] = 'O'
        case 3:
            mp.map[last_y][last_x - count[final_pos]] = 'O'
            
        
    
                
        

def main():
    #mp = Game_Map()
    #mp.create_map(20)
    #
    #mp.add_entity(1, 10, 9)
    #
    #mp.add_entity(1, 12, 10)
    #
    #mp.add_entity(1, 10, 11)
    #mp.add_entity(1, 10, 13)
    #
    #mp.add_entity(1, 9, 10)
    #mp.add_entity(1, 8, 10)
    #mp.add_entity(1, 7, 10)
    #mp.add_entity(1, 10, 10)
    cm = Command_handler()
    
    try:
        #cm.commands["START"]("6")
        cm.commands["TURN"]([["TURN"]["10,10"]])
    except:
        print("NON")
    
    return 0

if (__name__ == "__main__"):
    main()