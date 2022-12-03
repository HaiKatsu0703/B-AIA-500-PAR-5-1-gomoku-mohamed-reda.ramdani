#!/usr/bin/env python3
##
## EPITECH PROJECT, 2022
## B-AIA-500-PAR-5-1-gomoku-mohamed-reda.ramdani
## File description:
## test
##

from Map import *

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


def find_in_direction(mp, direction, step, x, y):
    count = 1
    while 1:
        if (count + x or count + y) > mp.map_size:
            break
        match direction:
            case "x":
                match step:
                    case 1:
                        if mp.map[y][x + count] != 'X':
                            break
                    case -1:
                        if mp.map[y][x - count] != 'X':
                            break
            case "y":
                match step:
                    case 1:
                        if mp.map[y + count][x] != 'X':
                            break
                    case -1:
                        if mp.map[y - count][x] != 'X':
                            break
        count+=1
    return count - 1
         

def test_2(mp):
    x_1 = []
    y_1 = []
    x_2 = []
    y_2 = []

    x = mp.log_actions[len(mp.log_actions) - 1][1]
    y = mp.log_actions[len(mp.log_actions) - 1][2]
    
    x_1.append(find_in_direction(mp, 'x', 1, x, y))
    x_1.append(find_in_direction(mp, 'x', -1, x, y))
    
    y_1.append(find_in_direction(mp, 'y', 1, x, y))
    y_1.append(find_in_direction(mp, 'y', -1, x, y))
    
    #if x_1[0] + 1 >= 3 and mp.check_empty(x + x_1[0] + 1, y) == 0:
    #    mp.add_entity(2, x + x_1[0] + 1, y)
    #    return
    #if x_1[1] + 1 >= 3 and mp.check_empty(x - x_1[1] - 1, y) == 0:
    #    mp.add_entity(2, x - x_1[1] - 1, y)
    #    return

    #print((x_1[0] + 1) + (x_1[1] + 1))
    #if (x_1[0] + 1) + (x_1[1] + 1) >= 3:
    #    if mp.check_empty(x + x_1[0] + 1, y) == 0:
    #        mp.add_entity(2, x + x_1[0] + 1, y)
    #        return
    #    elif (mp.check_empty(x - x_1[1] - 1, y) == 0):
    #        mp.add_entity(2, x - x_1[1] - 1, y)
    #        return

    if mp.check_empty(x + x_1[0] + 1, y) == 0:
        x_2.append(find_in_direction(mp, 'x', 1, x + x_1[0] + 1, y) + x_1[0])
    else:
        x_2.append(0)
    if mp.check_empty(x - x_1[1] - 1, y) == 0:
        x_2.append(find_in_direction(mp, 'x', -1, x - x_1[1] - 1, y) + x_1[1])
    else:
        x_2.append(0)

    #print(x_1, x_2)

    if (abs(x_1[0] - x_2[0]) > abs(x_1[1] - x_2[1])):
        if mp.check_empty(x + x_1[0] + 1, y) == 0:
            mp.add_entity(2, x + x_1[0] + 1, y)
            return
    if (abs(x_1[0] - x_2[0]) < abs(x_1[1] - x_2[1])):
        if mp.check_empty(x - x_1[1] - 1, y) == 0:
            mp.add_entity(2, x - x_1[1] - 1, y)
            return
            


    #if (x_2[0] + x_2[1]) + 1 >= 3 and max(x_2) == x_2[0]:
    #    if mp.check_empty(x + x_1[0] + 1, y) == 0:
    #        mp.add_entity(2, x + x_1[0] + 1, y)
    #        return
    #elif (x_2[0] + x_2[1]) + 1 >= 3 and max(x_2) == x_2[1]:
    #    if mp.check_empty(x - x_1[1] - 1, y) == 0:
    #        mp.add_entity(2, x - x_1[1] - 1, y)
    #        return

    
    #if max(x_2) >= 3 and max(x_2) == x_2[0]:
    #    mp.add_entity(2, x + x_1[(x_2.index(max(x_2)))] + 1, y)
    #    return
    #elif max(x_2) >= 3 and max(x_2) == x_2[1]:
    #    mp.add_entity(2, x - x_1[(x_2.index(max(x_2)))] - 1, y)
    #    return
    
    #if count_y1 + 1 == 3:
    #    mp.add_entity(2, x, y + count_y1 + 1)
    #    return
    #if count_y2 + 1 == 3:
    #    mp.add_entity(2, x, y - count_y2 - 1)
    #    return
    #if (count_y1 + 1) + (count_y2 + 1) >= 3:
    #    if mp.check_empty(x, y + count_y1 + 1) == 0:
    #        mp.add_entity(2, x, y + count_y1 + 1)
    #    elif (mp.check_empty(x, y - count_y1 - 1) == 0):
    #        mp.add_entity(2, x, y - count_y1 - 1)
    print("XD")

        

def main():
    mp = Game_Map()
    mp.create_map(20)    
    
    #mp.add_entity(1, 12, 10)
    #mp.add_entity(1, 11, 10)
    mp.add_entity(1, 8, 10)
    mp.add_entity(1, 7, 10)
    mp.add_entity(1, 6, 10)
    #mp.add_entity(1, 14, 10)
    #mp.add_entity(1, 13, 10)
    mp.add_entity(1, 10, 10)
    
    #mp.add_entity(1, 12, 10)
    #mp.add_entity(1, 11, 10)
    #mp.add_entity(2, 13, 10)
    #mp.add_entity(1, 10, 10)

    test_2(mp)
    mp.print_map()
    
    return 0

if (__name__ == "__main__"):
    main()


#mp.add_entity(1, 12, 10)
#mp.add_entity(1, 11, 10)
#mp.add_entity(1, 8, 10)
#mp.add_entity(1, 10, 10)
