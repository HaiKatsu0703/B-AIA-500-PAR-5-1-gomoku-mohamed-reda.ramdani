#!/usr/bin/env python3
##
## EPITECH PROJECT, 2022
## B-AIA-500-PAR-5-1-gomoku-mohamed-reda.ramdani
## File description:
## test
##

from Map import *

def check_in_range(mp, *args):
    for i in range (len(args)):    
        if args[i] < 0:
            return 1
        if args[i] >= mp.map_size:
            return 1
    return 0

def find_in_direction(mp, axe, step, x, y):
    count = 1
    while 1:
        match axe:
            case "x":
                match step:
                    case 1:
                        if check_in_range(mp, x + count) == 1:
                            break
                        if mp.map[y][x + count] != 'X':
                            break
                    case -1:
                        if check_in_range(mp, x - count) == 1:
                            break
                        if mp.map[y][x - count] != 'X':
                            break
            case "y":
                match step:
                    case 1:
                        if check_in_range(mp, y + count) == 1:
                            break
                        if mp.map[y + count][x] != 'X':
                            break
                    case -1:
                        if check_in_range(mp, y - count) == 1:
                            break
                        if mp.map[y - count][x] != 'X':
                            break
        count+=1
    return count - 1

def find_on_line(mp, axe, x, y):
    count_1 = 1
    count_2 = 1

    while 1:
        match axe:
            case 'x':
                if check_in_range(mp, x - count_1) == 1:
                    break
                if mp.map[y][x - count_1] != 'X':
                    break
            case 'y':
                if check_in_range(mp, y - count_1) == 1:
                    break
                if mp.map[y - count_1][x] != 'X':
                    break
        count_1 += 1
    while 1:
        match axe:
            case 'x':
                if check_in_range(mp, x + count_2) == 1:
                    break
                if mp.map[y][x + count_2] != 'X':
                    break
            case 'y':
                if check_in_range(mp, y + count_2) == 1:
                    break
                if mp.map[y + count_2][x] != 'X':
                    break
        count_2 += 1
    return (count_1 - 1, count_2 - 1)

def find_diagonal(mp, axe, x, y):
    count_1 = 1
    count_2 = 1

    while 1:
        match axe:
            case 'pos':
                if check_in_range(mp, y - count_1, x - count_1) == 1:
                    break
                if mp.map[y - count_1][x - count_1] != 'X':
                    break
            case 'neg':
                if check_in_range(mp, y + count_1, x - count_1) == 1:
                    break
                if mp.map[y + count_1][x - count_1] != 'X':
                    break
        count_1 += 1
    while 1:
        match axe:
            case 'pos':
                if check_in_range(mp, y + count_2, x + count_2) == 1:
                    break
                if mp.map[y + count_2][x + count_2] != 'X':
                    break
            case 'neg':
                if check_in_range(mp, y - count_2, x + count_2) == 1:
                    break
                if mp.map[y - count_2][x + count_2] != 'X':
                    break
        count_2 += 1
    return (count_1 - 1, count_2 - 1)
    
def check_alignement(mp, x, y):
    res_x = find_on_line(mp, 'x', x, y)
    res_y = find_on_line(mp, 'y', x, y)
    
    res_diag_pos = find_diagonal(mp, 'pos', x, y)
    res_diag_neg = find_diagonal(mp, 'neg', x, y)
    
    
    add_x = res_x[0] + res_x[1] + 1
    add_y = res_y[0] + res_y[1] + 1
        
    add_diag_pos = res_diag_pos[0] + res_diag_pos[1] + 1
    add_diag_neg = res_diag_neg[0] + res_diag_neg[1] + 1
    
#              Check alignement of four 

    if (add_x >= add_y and add_x == 4):
        if check_in_range(mp, x - res_x[0] - 1) == 0 and mp.check_empty(x - res_x[0] - 1, y) == 0:
            mp.add_entity(2, x - res_x[0] - 1, y)
            return "Found"
        elif check_in_range(mp, x + res_x[1] + 1) == 0 and mp.check_empty(x + res_x[1] + 1, y) == 0:
            mp.add_entity(2, x + res_x[1] + 1, y)
            return "Found"
    if add_x < add_y and add_y == 4:
        if check_in_range(mp, y - res_y[0] - 1) == 0 and mp.check_empty(x, y - res_y[0] - 1) == 0:
            mp.add_entity(2, x, y - res_y[0] - 1)
            return "Found"
        elif check_in_range(mp, y + res_y[1] + 1) == 0 and mp.check_empty(x, y + res_y[1] + 1) == 0:
            mp.add_entity(2, x, y + res_y[1] + 1)
            return "Found"

    if add_diag_pos >= add_diag_neg and add_diag_pos == 4:
        if check_in_range(mp, x - res_diag_pos[0] - 1, y - res_diag_pos[0] - 1) == 0 and mp.check_empty(x - res_diag_pos[0] - 1, y - res_diag_pos[0] - 1) == 0:
            mp.add_entity(2, x - res_diag_pos[0] - 1, y - res_diag_pos[0] - 1)
            return "Found"
        elif check_in_range(mp, x + res_diag_pos[1] + 1, y + res_diag_pos[1] + 1) == 0 and mp.check_empty(x + res_diag_pos[1] + 1, y + res_diag_pos[1] + 1) == 0:
            mp.add_entity(2, x + res_diag_pos[1] + 1, y + res_diag_pos[1] + 1)
    
            return "Found"
    if add_diag_pos < add_diag_neg and add_diag_neg == 4:
        if check_in_range(mp, x - res_diag_neg[0] - 1, y + res_diag_neg[0] + 1) == 0 and mp.check_empty(x - res_diag_neg[0] - 1, y + res_diag_neg[0] + 1) == 0:
            mp.add_entity(2, x - res_diag_neg[0] - 1, y + res_diag_neg[0] + 1)
            return "Found"
        elif check_in_range(mp, x + res_diag_neg[1] + 1, y - res_diag_neg[1] - 1) == 0 and mp.check_empty(x + res_diag_neg[1] + 1, y - res_diag_neg[1] - 1) == 0:
            mp.add_entity(2, x + res_diag_neg[1] + 1, y - res_diag_neg[1] - 1)
            return "Found"
    

#              Check alignement of three

    if (add_x >= add_y and add_x == 3):
        if check_in_range(mp, x - res_x[0] - 1) == 0 and mp.check_empty(x - res_x[0] - 1, y) == 0:
            mp.add_entity(2, x - res_x[0] - 1, y)
            return "Found"
        elif check_in_range(mp, x + res_x[1] + 1) == 0 and mp.check_empty(x + res_x[1] + 1, y) == 0:
            mp.add_entity(2, x + res_x[1] + 1, y)
            return "Found"
    elif add_x < add_y and add_y == 3:
        if check_in_range(mp, y - res_y[0] - 1) == 0 and mp.check_empty(x, y - res_y[0] - 1) == 0:
            mp.add_entity(2, x, y - res_y[0] - 1)
            return "Found"
        elif check_in_range(mp, y + res_y[1] + 1) == 0 and mp.check_empty(x, y + res_y[1] + 1) == 0:
            mp.add_entity(2, x, y + res_y[1] + 1)
            return "Found"
    
    if add_diag_pos >= add_diag_neg and add_diag_pos == 3:
        if check_in_range(mp, x - res_diag_pos[0] - 1, y - res_diag_pos[0] - 1) == 0 and mp.check_empty(x - res_diag_pos[0] - 1, y - res_diag_pos[0] - 1) == 0:
            mp.add_entity(2, x - res_diag_pos[0] - 1, y - res_diag_pos[0] - 1)
            return "Found"
        elif check_in_range(mp, x + res_diag_pos[1] + 1, y + res_diag_pos[1] + 1) == 0 and mp.check_empty(x + res_diag_pos[1] + 1, y + res_diag_pos[1] + 1) == 0:
            mp.add_entity(2, x + res_diag_pos[1] + 1, y + res_diag_pos[1] + 1)
            return "Found"
    if add_diag_pos < add_diag_neg and add_diag_neg == 3:
        if check_in_range(mp, x - res_diag_neg[0] - 1, y + res_diag_neg[0] + 1) == 0 and mp.check_empty(x - res_diag_neg[0] - 1, y + res_diag_neg[0] + 1) == 0:
            mp.add_entity(2, x - res_diag_neg[0] - 1, y + res_diag_neg[0] + 1)
            return "Found"
        elif check_in_range(mp, x + res_diag_neg[1] + 1, y - res_diag_neg[1] - 1) == 0 and mp.check_empty(x + res_diag_neg[1] + 1, y - res_diag_neg[1] - 1) == 0:
            mp.add_entity(2, x + res_diag_neg[1] + 1, y - res_diag_neg[1] - 1)
            return "Found"
    return (res_x, res_y, res_diag_pos, res_diag_neg)
        
         

def test_2(mp):
    x = mp.log_actions[len(mp.log_actions) - 1][1]
    y = mp.log_actions[len(mp.log_actions) - 1][2]
    
    res_ali = check_alignement(mp, x, y)
    
    if res_ali == "Found":
        return "Found"
    
    add_x_left = find_in_direction(mp, 'x', -1, x - res_ali[0][0] - 1, y) + res_ali[0][0] + res_ali[0][1] + 1
    add_x_right = find_in_direction(mp, 'x', 1, x + res_ali[0][1] + 1, y) + res_ali[0][0] + res_ali[0][1] + 1

    add_y_up = find_in_direction(mp, 'y', -1, x, y - res_ali[1][0] - 1) + res_ali[1][0] + res_ali[1][1] + 1
    add_y_down = find_in_direction(mp, 'y', 1, x, y + res_ali[1][1] + 1) + res_ali[1][0] + res_ali[1][1] + 1
    
    add_diag_pos_1 = find_diagonal(mp, "pos", x - res_ali[2][0] - 1, y - res_ali[2][0] - 1)
    add_diag_pos_2 = find_diagonal(mp, "pos", x + res_ali[2][1] + 1, y - res_ali[2][1] + 1)
    
    add_diag_neg_1 = find_diagonal(mp, "neg", x - res_ali[3][0] - 1, y + res_ali[3][0] + 1)
    add_diag_neg_2 = find_diagonal(mp, "neg", x + res_ali[3][1] + 1, y - res_ali[3][1] - 1)

    add_x_left +=  res_ali[0][0] + res_ali[0][1] + 2
    add_x_right +=  res_ali[0][0] + res_ali[0][1] + 2

    add_y_up +=  res_ali[1][0] + res_ali[1][1] + 2
    add_y_down +=  res_ali[1][0] + res_ali[1][1] + 2

    add_diag_pos_1 = add_diag_pos_1[0] + add_diag_pos_1[1] + 1
    add_diag_pos_2 = add_diag_pos_2[0] + add_diag_pos_2[1] + 1

    add_diag_neg_1 = add_diag_neg_1[0] + add_diag_neg_1[1] + 1
    add_diag_neg_2 = add_diag_neg_2[0] + add_diag_neg_2[1] + 1
    
    if (add_x_left >= add_x_right and add_x_left >= 4):
        if check_in_range(mp, x - res_ali[0][0] - 1) == 0 and mp.check_empty(x - res_ali[0][0] - 1, y) == 0:
            mp.add_entity(2, x - res_ali[0][0] - 1, y)
            return "Found"
    if add_x_left < add_x_right and add_x_right >= 4:
        if check_in_range(mp, x + res_ali[0][1] + 1) == 0 and mp.check_empty(x + res_ali[0][1] + 1, y) == 0:
            mp.add_entity(2, x + res_ali[0][1] + 1, y)
            return "Found"

    if (add_y_up >= add_y_down and add_y_up >= 4):
        if check_in_range(mp, y - res_ali[1][0] - 1) == 0 and mp.check_empty(x, y - res_ali[1][0] - 1) == 0:
            mp.add_entity(2, x, y - res_ali[1][0] - 1)
            return "Found"
    if (add_y_up < add_y_down and add_y_down >= 4):
        if check_in_range(mp, y + res_ali[1][1] + 1) == 0 and mp.check_empty(x, y + res_ali[1][1] + 1) == 0:
            mp.add_entity(2, x, y + res_ali[1][1] + 1)
            return "Found"
    
    if (add_diag_pos_1 >= add_diag_pos_2 and add_diag_pos_1 >= 4):
        if check_in_range(mp, x - res_ali[2][0] - 1, y - res_ali[2][0] - 1) == 0 and mp.check_empty(x - res_ali[2][0] - 1, y - res_ali[2][0] - 1) == 0:
            mp.add_entity(2, x - res_ali[2][0] - 1, y - res_ali[2][0] - 1)
            return "Found"
    if (add_diag_pos_1 < add_diag_pos_2 and add_diag_pos_2 >= 4):
        if check_in_range(mp, x + res_ali[2][1] + 1, y + res_ali[2][1] + 1) == 0 and mp.check_empty(x + res_ali[2][1] + 1, y + res_ali[2][1] + 1) == 0:
            mp.add_entity(2, x + res_ali[2][1] + 1, y + res_ali[2][1] + 1)
            return "Found"
    
    if (add_diag_neg_1 >= add_diag_neg_2 and add_diag_neg_1 >= 4):
        if check_in_range(mp, x - res_ali[3][0] - 1, y + res_ali[3][0] + 1) == 0 and mp.check_empty(x - res_ali[3][0] - 1, y + res_ali[3][0] + 1) == 0:
            mp.add_entity(2, x - res_ali[3][0] - 1, y + res_ali[3][0] + 1)
            return "Found"
    if (add_diag_neg_1 < add_diag_neg_2 and add_diag_neg_2 >= 4):
        if check_in_range(mp, x + res_ali[3][1] + 1, y - res_ali[3][1] - 1) == 0 and mp.check_empty(x + res_ali[3][1] + 1, y - res_ali[3][1] - 1) == 0:
            mp.add_entity(2, x + res_ali[3][1] + 1, y - res_ali[3][1] - 1)
            return "Found"
    return "Nothing"

def fourth_third_bigger_rules(mp):
    x = mp.log_actions[len(mp.log_actions) - 1][1]
    y = mp.log_actions[len(mp.log_actions) - 1][2]

    res_x = find_on_line(mp, 'x', x, y)
    res_y = find_on_line(mp, 'y', x, y)
    
    res_diag_pos = find_diagonal(mp, 'pos', x, y)
    res_diag_neg = find_diagonal(mp, 'neg', x, y)
    
    
    add_x = res_x[0] + res_x[1] + 1
    add_y = res_y[0] + res_y[1] + 1
        
    add_diag_pos = res_diag_pos[0] + res_diag_pos[1] + 1
    add_diag_neg = res_diag_neg[0] + res_diag_neg[1] + 1
    
    add_x_left = find_in_direction(mp, 'x', -1, x - res_x[0] - 1, y) + res_x[0] + res_x[1] + 1
    add_x_right = find_in_direction(mp, 'x', 1, x + res_x[1] + 1, y) + res_x[0] + res_x[1] + 1

    add_y_up = find_in_direction(mp, 'y', -1, x, y - res_y[0] - 1) + res_y[0] + res_y[1] + 1
    add_y_down = find_in_direction(mp, 'y', 1, x, y + res_y[1] + 1) + res_y[0] + res_y[1] + 1

    add_diag_pos_1 = find_diagonal(mp, "pos", x - res_diag_pos[0] - 1, y - res_diag_pos[0] - 1)
    add_diag_pos_2 = find_diagonal(mp, "pos", x + res_diag_pos[1] + 1, y - res_diag_pos[1] + 1)

    add_diag_neg_1 = find_diagonal(mp, "neg", x - res_diag_neg[0] - 1, y + res_diag_neg[0] + 1)
    add_diag_neg_2 = find_diagonal(mp, "neg", x + res_diag_neg[1] + 1, y - res_diag_neg[1] - 1)
    
    add_x_left +=  res_x[0] + res_x[1] + 2
    add_x_right +=  res_x[0] + res_x[1] + 2

    add_y_up +=  res_y[0] + res_y[1] + 2
    add_y_down +=  res_y[0] + res_y[1] + 2

    add_diag_pos_1 = add_diag_pos_1[0] + add_diag_pos_1[1] + 1
    add_diag_pos_2 = add_diag_pos_2[0] + add_diag_pos_2[1] + 1

    add_diag_neg_1 = add_diag_neg_1[0] + add_diag_neg_1[1] + 1
    add_diag_neg_2 = add_diag_neg_2[0] + add_diag_neg_2[1] + 1


    #####
    if (add_x >= add_y and add_x == 3):
        if check_in_range(mp, x - res_x[0] - 1) == 0 and mp.check_empty(x - res_x[0] - 1, y) == 0:
            mp.add_entity(2, x - res_x[0] - 1, y)
            return "Found"
        elif check_in_range(mp, x + res_x[1] + 1) == 0 and mp.check_empty(x + res_x[1] + 1, y) == 0:
            mp.add_entity(2, x + res_x[1] + 1, y)
            return "Found"
    elif add_x < add_y and add_y == 3:
        if check_in_range(mp, y - res_y[0] - 1) == 0 and mp.check_empty(x, y - res_y[0] - 1) == 0:
            mp.add_entity(2, x, y - res_y[0] - 1)
            return "Found"
        elif check_in_range(mp, y + res_y[1] + 1) == 0 and mp.check_empty(x, y + res_y[1] + 1) == 0:
            mp.add_entity(2, x, y + res_y[1] + 1)
            return "Found"
    
    if add_diag_pos >= add_diag_neg and add_diag_pos == 3:
        if check_in_range(mp, x - res_diag_pos[0] - 1, y - res_diag_pos[0] - 1) == 0 and mp.check_empty(x - res_diag_pos[0] - 1, y - res_diag_pos[0] - 1) == 0:
            mp.add_entity(2, x - res_diag_pos[0] - 1, y - res_diag_pos[0] - 1)
            return "Found"
        elif check_in_range(mp, x + res_diag_pos[1] + 1, y + res_diag_pos[1] + 1) == 0 and mp.check_empty(x + res_diag_pos[1] + 1, y + res_diag_pos[1] + 1) == 0:
            mp.add_entity(2, x + res_diag_pos[1] + 1, y + res_diag_pos[1] + 1)
            return "Found"
    if add_diag_pos < add_diag_neg and add_diag_neg == 3:
        if check_in_range(mp, x - res_diag_neg[0] - 1, y + res_diag_neg[0] + 1) == 0 and mp.check_empty(x - res_diag_neg[0] - 1, y + res_diag_neg[0] + 1) == 0:
            mp.add_entity(2, x - res_diag_neg[0] - 1, y + res_diag_neg[0] + 1)
            return "Found"
        elif check_in_range(mp, x + res_diag_neg[1] + 1, y - res_diag_neg[1] - 1) == 0 and mp.check_empty(x + res_diag_neg[1] + 1, y - res_diag_neg[1] - 1) == 0:
            mp.add_entity(2, x + res_diag_neg[1] + 1, y - res_diag_neg[1] - 1)
            return "Found"
    ######
    if (add_x_left >= add_x_right and add_x_left >= 4):
        if check_in_range(mp, x - res_x[0] - 1) == 0 and mp.check_empty(x - res_x[0] - 1, y) == 0:
            mp.add_entity(2, x - res_x[0] - 1, y)
            return "Found"
    if add_x_left < add_x_right and add_x_right >= 4:
        if check_in_range(mp, x + res_x[1] + 1) == 0 and mp.check_empty(x + res_x[1] + 1, y) == 0:
            mp.add_entity(2, x + res_x[1] + 1, y)
            return "Found"

    if (add_y_up >= add_y_down and add_y_up >= 4):
        if check_in_range(mp, y - res_y[0] - 1) == 0 and mp.check_empty(x, y - res_y[0] - 1) == 0:
            mp.add_entity(2, x, y - res_y[0] - 1)
            return "Found"
    if (add_y_up < add_y_down and add_y_down >= 4):
        if check_in_range(mp, y + res_y[1] + 1) == 0 and mp.check_empty(x, y + res_y[1] + 1) == 0:
            mp.add_entity(2, x, y + res_y[1] + 1)
            return "Found"
    
    if (add_diag_pos_1 >= add_diag_pos_2 and add_diag_pos_1 >= 4):
        if check_in_range(mp, x - res_diag_pos[0] - 1, y - res_diag_pos[0] - 1) == 0 and mp.check_empty(x - res_diag_pos[0] - 1, y - res_diag_pos[0] - 1) == 0:
            mp.add_entity(2, x - res_diag_pos[0] - 1, y - res_diag_pos[0] - 1)
            return "Found"
    if (add_diag_pos_1 < add_diag_pos_2 and add_diag_pos_2 >= 4):
        if check_in_range(mp, x + res_diag_pos[1] + 1, y + res_diag_pos[1] + 1) == 0 and mp.check_empty(x + res_diag_pos[1] + 1, y + res_diag_pos[1] + 1) == 0:
            mp.add_entity(2, x + res_diag_pos[1] + 1, y + res_diag_pos[1] + 1)
            return "Found"
    
    if (add_diag_neg_1 >= add_diag_neg_2 and add_diag_neg_1 >= 4):
        if check_in_range(mp, x - res_diag_neg[0] - 1, y + res_diag_neg[0] + 1) == 0 and mp.check_empty(x - res_diag_neg[0] - 1, y + res_diag_neg[0] + 1) == 0:
            mp.add_entity(2, x - res_diag_neg[0] - 1, y + res_diag_neg[0] + 1)
            return "Found"
    if (add_diag_neg_1 < add_diag_neg_2 and add_diag_neg_2 >= 4):
        if check_in_range(mp, x + res_diag_neg[1] + 1, y - res_diag_neg[1] - 1) == 0 and mp.check_empty(x + res_diag_neg[1] + 1, y - res_diag_neg[1] - 1) == 0:
            mp.add_entity(2, x + res_diag_neg[1] + 1, y - res_diag_neg[1] - 1)
            return "Found"
    return "Nothing"
    

        

def main():
    mp = Game_Map()
    mp.create_map(20)    
    
    #mp.add_entity(2, 3, 4)
    #mp.add_entity(2, 14, 10)

    #mp.add_entity(1, 19, 0)
    #mp.add_entity(1, 18, 1)
    #mp.add_entity(1, 16, 3)
    #mp.add_entity(1, 15, 4)
    
    #mp.add_entity(1, 0, 2)
    #mp.add_entity(1, 1, 1)
    #mp.add_entity(1, 2, 0)
    
    #mp.add_entity(1, 8, 8)
    #mp.add_entity(1, 11, 11)
    #mp.add_entity(1, 10, 10)
    
    
    mp.add_entity(1, 10, 10)

    fourth_third_bigger_rules(mp)
    #test_2(mp)
    mp.print_map()
    
    return 0

if (__name__ == "__main__"):
    main()


#mp.add_entity(1, 12, 10)
#mp.add_entity(1, 11, 10)
#mp.add_entity(1, 8, 10)
#mp.add_entity(1, 10, 10)


#                                 Horizontal suite de 4
#mp.add_entity(1, 13, 10)
#mp.add_entity(1, 12, 10)
#mp.add_entity(1, 11, 10)
#mp.add_entity(1, 10, 10)

#                                 Vertical suite de 4
#mp.add_entity(2, 10, 6)
#mp.add_entity(1, 10, 7)
#mp.add_entity(1, 10, 8)
#mp.add_entity(1, 10, 9)
#mp.add_entity(1, 10, 10)

#                                 Vertical suite de 3
#mp.add_entity(2, 10, 7)
#mp.add_entity(1, 10, 8)
#mp.add_entity(1, 10, 9)
#mp.add_entity(1, 10, 10)

#                                 Horizontal suite de 3
#mp.add_entity(2, 9, 10)
#mp.add_entity(1, 12, 10)
#mp.add_entity(1, 11, 10)
#mp.add_entity(1, 10, 10)

#                                 Diagonal_pos suite de 4
#mp.add_entity(2, 6, 6)
#mp.add_entity(1, 7, 7)
#mp.add_entity(1, 8, 8)
#mp.add_entity(1, 9, 9)
#mp.add_entity(1, 10, 10)

#                                 Diagonal_neg suite de 4
#mp.add_entity(2, 8, 12)
#mp.add_entity(1, 9, 11)
#mp.add_entity(1, 12, 8)
#mp.add_entity(1, 11, 9)
#mp.add_entity(1, 10, 10)

#                                 Horizontal open-end suite de 4
#mp.add_entity(1, 14, 10)
#mp.add_entity(1, 13, 10)
#mp.add_entity(1, 12, 10)
#mp.add_entity(1, 10, 10)

#                                 Vertical open-end suite de 4
#mp.add_entity(1, 10, 6)
#mp.add_entity(1, 10, 7)
#mp.add_entity(1, 10, 9)
#mp.add_entity(1, 10, 10)

#                                 Diagonal open-end suite de 4
#mp.add_entity(1, 14, 6)
#mp.add_entity(1, 13, 7)
#mp.add_entity(1, 11, 9)
#mp.add_entity(1, 10, 10)