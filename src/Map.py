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
        if entity == 1:
            self.map[y][x] = 'X'
            self.add_to_log(1, x, y)
        elif entity == 2:
            self.map[y][x] = 'O'
            self.add_to_log(2, x, y)
    
    def print_map(self):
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