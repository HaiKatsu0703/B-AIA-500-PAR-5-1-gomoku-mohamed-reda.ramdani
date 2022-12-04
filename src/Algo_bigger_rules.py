##
# EPITECH PROJECT, 2022
# B-AIA-500-PAR-5-1-gomoku-mohamed-reda.ramdani
# File description:
# Algo_bigger_rules
##

#from Map import *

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

def append_in_list(lst, *argv):
    for i in range (len(argv)):
        lst.append(argv[i])
    return lst

def fourth_third_bigger_rules(mp):    
    first = []
    second = []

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
    
    add_x_left +=  res_x[0] + res_x[1] + 1
    add_x_right +=  res_x[0] + res_x[1] + 1

    add_y_up +=  res_y[0] + res_y[1]
    add_y_down +=  res_y[0] + res_y[1]

    add_diag_pos_1 = add_diag_pos_1[0] + add_diag_pos_1[1] + 1
    add_diag_pos_2 = add_diag_pos_2[0] + add_diag_pos_2[1] + 1

    add_diag_neg_1 = add_diag_neg_1[0] + add_diag_neg_1[1] + 1
    add_diag_neg_2 = add_diag_neg_2[0] + add_diag_neg_2[1] + 1
    
    first = append_in_list(first, add_x, add_y, add_diag_pos, add_diag_neg, add_x_left, add_x_right, add_y_up, add_y_down, add_diag_pos_1, add_diag_pos_2, add_diag_neg_1, add_diag_neg_2)
    first = append_in_list(first, add_x_left, add_x_right, add_y_up, add_y_down, add_diag_pos_1, add_diag_pos_2, add_diag_neg_1, add_diag_neg_2)
    
    #first.append()
    
    #print(add_x, add_y, add_x_left, add_x_right, add_y_up, add_y_down, add_diag_pos_1, add_diag_pos_2, add_diag_neg_1, add_diag_neg_2)

    if (add_x_left >= add_x_right and add_x_left >= add_y_down and add_x_left >= add_y_up and add_x_left >= 5 and add_x_left >= add_diag_pos_1 and add_x_left >= add_diag_pos_2):
        if check_in_range(mp, x - res_x[0] - 1) == 0 and mp.check_empty(x - res_x[0] - 1, y) == 0:
            mp.add_entity(2, x - res_x[0] - 1, y)
            print(str(x - res_x[0] - 1) + "," + str(y), flush=True)
            #print(add_x_left, add_x_right)
            return "Found"
    if add_x_left <= add_x_right and add_x_right >= 5 and add_x_right >= add_diag_pos_1 and add_x_right >= add_diag_pos_2:
        if check_in_range(mp, x + res_x[1] + 1) == 0 and mp.check_empty(x + res_x[1] + 1, y) == 0:
            mp.add_entity(2, x + res_x[1] + 1, y)
            print(str(x + res_x[1] + 1) + "," + str(y), flush=True)
            return "Found"

    if (add_y_up >= add_y_down and add_y_up >= 5 and add_y_up >= add_diag_pos_1 and add_y_up >= add_diag_pos_2):
        if check_in_range(mp, y - res_y[0] - 1) == 0 and mp.check_empty(x, y - res_y[0] - 1) == 0:
            mp.add_entity(2, x, y - res_y[0] - 1)
            print(str(x) + "," + str(y - res_y[0] - 1), flush=True)
            return "Found"
    if (add_y_up <= add_y_down and add_y_down >= 5 and add_y_down >= add_diag_pos_1 and add_y_down >= add_diag_pos_2):
        if check_in_range(mp, y + res_y[1] + 1) == 0 and mp.check_empty(x, y + res_y[1] + 1) == 0:
            mp.add_entity(2, x, y + res_y[1] + 1)
            print(str(x) + "," + str(y + res_y[1] + 1), flush=True)
            return "Found"
    if (add_diag_pos_1 >= add_diag_pos_2 and add_diag_pos_1 >= 5):
        if check_in_range(mp, x - res_diag_pos[0] - 1, y - res_diag_pos[0] - 1) == 0 and mp.check_empty(x - res_diag_pos[0] - 1, y - res_diag_pos[0] - 1) == 0:
            mp.add_entity(2, x - res_diag_pos[0] - 1, y - res_diag_pos[0] - 1)
            print(str(x - res_diag_pos[0] - 1) + "," + str(y - res_diag_pos[0] - 1), flush=True)
            return "Found"
    if (add_diag_pos_1 <= add_diag_pos_2 and add_diag_pos_2 >= 5):
        if check_in_range(mp, x + res_diag_pos[1] + 1, y + res_diag_pos[1] + 1) == 0 and mp.check_empty(x + res_diag_pos[1] + 1, y + res_diag_pos[1] + 1) == 0:
            mp.add_entity(2, x + res_diag_pos[1] + 1, y + res_diag_pos[1] + 1)
            print(str(x + res_diag_pos[1] + 1) + "," + str(y + res_diag_pos[1] + 1), flush=True)
            return "Found"
    
    if (add_diag_neg_1 >= add_diag_neg_2 and add_diag_neg_1 >= 5):
        if check_in_range(mp, x - res_diag_neg[0] - 1, y + res_diag_neg[0] + 1) == 0 and mp.check_empty(x - res_diag_neg[0] - 1, y + res_diag_neg[0] + 1) == 0:
            mp.add_entity(2, x - res_diag_neg[0] - 1, y + res_diag_neg[0] + 1)
            print(str(x - res_diag_neg[0] - 1) + "," + str(y + res_diag_neg[0] + 1), flush=True)
            return "Found"
    if (add_diag_neg_1 <= add_diag_neg_2 and add_diag_neg_2 >= 5):
        if check_in_range(mp, x + res_diag_neg[1] + 1, y - res_diag_neg[1] - 1) == 0 and mp.check_empty(x + res_diag_neg[1] + 1, y - res_diag_neg[1] - 1) == 0:
            mp.add_entity(2, x + res_diag_neg[1] + 1, y - res_diag_neg[1] - 1)
            print(str(x + res_diag_neg[1] + 1) + "," + str(y - res_diag_neg[1] - 1), flush=True)
            return "Found"
    #####
    if ((add_x >= add_y and add_x >= 5) and add_x >= add_diag_pos and add_x >= add_diag_neg):
        if check_in_range(mp, x - res_x[0] - 1) == 0 and mp.check_empty(x - res_x[0] - 1, y) == 0:
            mp.add_entity(2, x - res_x[0] - 1, y)
            print(str(x - res_x[0] - 1) + "," + str(y), flush=True)
            return "Found"
        elif check_in_range(mp, x + res_x[1] + 1) == 0 and mp.check_empty(x + res_x[1] + 1, y) == 0:
            mp.add_entity(2, x + res_x[1] + 1, y)
            print(str(x + res_x[1] + 1) + "," + str(y), flush=True)
            return "Found"
    elif add_x <= add_y and add_y >= 5 and add_x > add_diag_pos and add_x > add_diag_neg:
        if check_in_range(mp, y - res_y[0] - 1) == 0 and mp.check_empty(x, y - res_y[0] - 1) == 0:
            mp.add_entity(2, x, y - res_y[0] - 1)
            print(str(x) + "," + str(y - res_y[0] - 1), flush=True)
            return "Found"
        elif check_in_range(mp, y + res_y[1] + 1) == 0 and mp.check_empty(x, y + res_y[1] + 1) == 0:
            mp.add_entity(2, x, y + res_y[1] + 1)
            print(str(x) + "," + str(y + res_y[1] + 1), flush=True)
            return "Found"
    
    if add_diag_pos >= add_diag_neg and add_diag_pos >= 5:
        if check_in_range(mp, x - res_diag_pos[0] - 1, y - res_diag_pos[0] - 1) == 0 and mp.check_empty(x - res_diag_pos[0] - 1, y - res_diag_pos[0] - 1) == 0:
            mp.add_entity(2, x - res_diag_pos[0] - 1, y - res_diag_pos[0] - 1)
            print(str(x - res_diag_pos[0] - 1) + "," + str(y - res_diag_pos[0] - 1), flush=True)
            return "Found"
        elif check_in_range(mp, x + res_diag_pos[1] + 1, y + res_diag_pos[1] + 1) == 0 and mp.check_empty(x + res_diag_pos[1] + 1, y + res_diag_pos[1] + 1) == 0:
            mp.add_entity(2, x + res_diag_pos[1] + 1, y + res_diag_pos[1] + 1)
            print(str(x + res_diag_pos[1] + 1) + "," + str(y + res_diag_pos[1] + 1), flush=True)
            return "Found"
    if add_diag_pos <= add_diag_neg and add_diag_neg >= 5 :
        if check_in_range(mp, x - res_diag_neg[0] - 1, y + res_diag_neg[0] + 1) == 0 and mp.check_empty(x - res_diag_neg[0] - 1, y + res_diag_neg[0] + 1) == 0:
            mp.add_entity(2, x - res_diag_neg[0] - 1, y + res_diag_neg[0] + 1)
            print(str(x - res_diag_neg[0] - 1) + "," + str(y + res_diag_neg[0] + 1), flush=True)
            return "Found"
        elif check_in_range(mp, x + res_diag_neg[1] + 1, y - res_diag_neg[1] - 1) == 0 and mp.check_empty(x + res_diag_neg[1] + 1, y - res_diag_neg[1] - 1) == 0:
            mp.add_entity(2, x + res_diag_neg[1] + 1, y - res_diag_neg[1] - 1)
            print(str(x + res_diag_neg[1] + 1) + "," + str(y - res_diag_neg[1] - 1), flush=True)
            return "Found"
    ######
    return "Nothing"