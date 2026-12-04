def parse_line(line: str) -> int:
    cnt_quest = 0
    cnt_alpha = 0
    for c in line:
        if c == '?':
            cnt_quest += 1
        else:
            cnt_alpha += 1
    cnt = cnt_quest + cnt_alpha
    if cnt_quest == cnt or cnt_alpha == 1:
        return 1
    elif cnt_alpha == cnt:

def fill_line(line: str) -> int:
    l = len(line)
    s = "roygbv"


def get_rep_unit(line: str) -> int:
    l = len(line)
    unit_l = 1
    while unit_l < l:
        if l % unit_l == 0:
            n_units = l / unit_l
        else:
            n_units = l / unit_l + 1
        res = n_units * line[:unit_l]  
        if res[:l] == line:
            return n_units
        unit_l += 1
    return unit_l

def barcode_instruct(line: str) -> int:

if __name__ == "__main__":
    with open('day4_input.txt') as f:
        barcode = [line.strip() for line in f if line.strip()]
    for line in barcode:



