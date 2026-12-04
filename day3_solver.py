with open('day3_input.txt') as f:
    tree_map = [line.strip() for line in f if line.strip()]
#print(tree_map)
map_l = len(tree_map[0])
map_h = len(tree_map)
# length and height of map equal to 141

class treeMap:
    def __init__(self, map_l, map_h):
        self.map_l = map_l
        self.map_h = map_h




