pattern = "roygbv"

def find_pos(c: str) -> int:
    i = 0
    for color in pattern:
        if c == color:
            return i
        i += 1
    return -1

def find_step(pos_next: str, pos_now: str) -> int:
    diff = find_pos(pos_next) - find_pos(pos_now)
    if diff < 0:
        return diff % 6
    elif diff == 0:
        return 6
    else:
        return diff

def traverse(prog: str) -> int:
    res = 0
    pos_now = "r"
    n = len(prog)
    for i in range(n):
        pos_next = prog[i]
        res += find_step(pos_next, pos_now)
        pos_now = pos_next
    return res

def find_maxi_index(pos_now: str, remain_prog: str) -> tuple[int, int]:
    max_dist = 0
    i = 0
    max_i = 0
    l = len(remain_prog)
    for i in range(l):
        dist = find_step(remain_prog[i], pos_now)
        if dist == 6:
            return 6, i
        if dist > max_dist:
            max_dist, max_i = dist, i
    return max_dist, max_i

def farthest_traverse(prog: str) -> int:
    res = 0
    pos_now = "r"
    n = len(prog)
    for i in range(n):
        dist, pos_next = find_maxi_index(pos_now, prog)
        pos_now = prog[pos_next]
        res += dist
        if pos_next < n:
            prog = prog[:pos_next] + prog[pos_next + 1:]
        else:
            prog = prog[:pos_next]
    return res

if __name__ == "__main__":
    with open('day2_input.txt') as f:
        prog = f.read().strip()
    # print(traverse(prog))
    print(farthest_traverse(prog))
