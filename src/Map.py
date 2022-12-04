##
## EPITECH PROJECT, 2022
## B-AIA-500-PAR-5-1-gomoku-mohamed-reda.ramdani
## File description:
## Map
##

class Game_Map():
    def __init__(self):
        self.map = []
        self.map_size = 0
        self.log_actions = []
        self.min_pos = []
        self.max_pos = []
    
    def create_map(self, size):
        line = []
        self.map_size = size

        for i in range (size):
            line.append(" ")
        
        for i in range (size):
            self.map.append(line.copy())
    
    def check_empty(self, x, y):
        if self.map[y][x] != " ":
            return 1
        return 0
    
    def add_entity(self, entity, x, y):
        self.check_work_boundaries(x, y)
        if entity == 1:
            self.map[y][x] = 'X'
            self.add_to_log(1, x, y)
        elif entity == 2:
            self.map[y][x] = 'O'
            self.add_to_log(2, x, y)
    
    def print_map(self):
        print(end='  ')
        for i in range (len(self.map)):
            if i >= 10:
                print(i, end='   ')    
            else:
                print(i, end='    ')
        print()
        for i in range (len(self.map)):
            print(self.map[i], i, flush=True)

    def add_to_log(self, entity, x, y):
        coord = []
        coord.append(entity)
        coord.append(x)
        coord.append(y)
        self.log_actions.append(coord)
    
    def print_log(self):
        for i in range (len(self.log_actions)):
            print(self.log_actions[i], flush=True)
    
    def put_to_list(self, *argv):
        lst = []
        for i in range (len(argv)):
            lst.append(argv[i])
        return lst
    
    def check_work_boundaries(self, pos_x, pos_y):
        if len(self.min_pos) == 0:
            self.min_pos = self.put_to_list(pos_x, pos_y)
            return
        if len(self.max_pos) == 0:
            self.max_pos = self.put_to_list(pos_x, pos_y)
            return
        
        if (pos_x < self.min_pos[0]):
            self.min_pos[0] = pos_x
        elif (pos_x > self.max_pos[0]):
            self.max_pos[0] = pos_x
        if (pos_y < self.min_pos[1]):
            self.min_pos[1] = pos_x
        elif (pos_y > self.max_pos[1]):
            self.max_pos[1] = pos_y

    def print_boudaries(self):
        print(self.min_pos, self.max_pos, flush=True)