class TreeMap:
    def __init__(self, treemap: list[str]):
        self.treemap = treemap
        self.map_l = len(treemap[0])
        self.map_h = len(treemap)

    def find_hash_in_row(self, start_row: int, start_col: int) -> int:
        # start position: a '#'
        # start row range: start_row + 1 to map_h - 1
        # start col range: start_col + 1 to map_l - 1
        for i in range(start_row + 1, self.map_h):
            if self.treemap[i][start_col] == "#":
                return i
        return -1
    
    def find_hash_in_col(self, start_row: int, start_col: int) -> int:
        for j in range(start_col + 1, self.map_l):
            if self.treemap[start_row][j] == "#":
                return j
        return -1

    def find_square_at_pos(self, start_row: int, start_col: int) -> int:
        cnt_square = 0
        fix_row = 0
        r = start_row
        while fix_row < self.map_h and fix_row != -1:
            fix_row = self.find_hash_in_row(start_row, start_col)
            sqr_l = fix_row - r
            if start_col + sqr_l >= self.map_l or fix_row == -1:
                start_row = fix_row
                continue
            if self.treemap[r][start_col + sqr_l] == "#" and self.treemap[fix_row][start_col + sqr_l] == "#":
                cnt_square += 1
            start_row = fix_row
        return cnt_square

    def find_square_in_map(self) -> int:
        fin_cnt = 0
        for i in range(0, self.map_h - 1):
            for j in range(0, self.map_l - 1):
                if self.treemap[i][j] != "#":
                    continue
                fin_cnt += self.find_square_at_pos(i, j)
        return fin_cnt

    def rotate_sqr(self, start_row: int, start_col: int, end_row: int, end_col: int) -> int:
        pos_dia_row = start_row + start_col - end_col
        pos_dia_col = start_col + end_row - start_row
        pos_last_row = end_row + start_col - end_col
        pos_last_col = end_col + end_row - start_row
        if pos_dia_row >= self.map_h or pos_dia_col >= self.map_l or pos_last_row >= self.map_l or pos_last_col >= self.map_h:
            return 0
        if self.treemap[pos_dia_row][pos_dia_col] == "#" and self.treemap[pos_last_row][pos_last_col] == "#":
            return 1
        return 0

    def find_rotated_sqr_in_map(self) -> int:
        cnt = 0
        for i in range(self.map_h - 1):
            for j in range(self.map_l - 1):
                if self.treemap[i][j] != "#":
                    continue
                for k in range(i + 1, self.map_h):
                    for l in range(0, j + 1):
                        if self.treemap[k][l] != "#":
                            continue
                        cnt += self.rotate_sqr(i, j, k, l)
        return cnt

if __name__ == "__main__":
    with open('day3_input.txt') as f:
        treemap = [line.strip() for line in f if line.strip()]
    tm = TreeMap(treemap)
    print(tm.find_rotated_sqr_in_map())
