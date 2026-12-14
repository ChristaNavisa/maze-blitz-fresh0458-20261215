import os
import sys

_BITS = bytes.maketrans(b"#.SE", b"0111")
_WALL = bytes.maketrans(b"#.SE", b"\x01\x00\x00\x00")


def _bitboard(open_mask, stride, start_bit, goal_bit):
    front_a = start_bit
    front_b = goal_bit
    rest_a = open_mask ^ start_bit
    rest_b = open_mask ^ goal_bit
    layers_a = [front_a]
    layers_b = [front_b]
    dist_a = 0
    dist_b = 0
    count_a = 1
    count_b = 1
    steps = 0
    while front_a and front_b:
        if steps == 64 and count_a <= 6 and count_b <= 6:
            return None
        steps += 1
        if count_a <= count_b:
            nxt = (
                (front_a << 1)
                | (front_a >> 1)
                | (front_a << stride)
                | (front_a >> stride)
            ) & rest_a
            dist_a += 1
            if nxt & rest_b != nxt:
                for k, layer in enumerate(layers_b):
                    if nxt & layer:
                        return dist_a + k
            rest_a ^= nxt
            front_a = nxt
            count_a = nxt.bit_count()
            layers_a.append(nxt)
        else:
            nxt = (
                (front_b << 1)
                | (front_b >> 1)
                | (front_b << stride)
                | (front_b >> stride)
            ) & rest_b
            dist_b += 1
            if nxt & rest_a != nxt:
                for k, layer in enumerate(layers_a):
                    if nxt & layer:
                        return dist_b + k
            rest_b ^= nxt
            front_b = nxt
            count_b = nxt.bit_count()
            layers_b.append(nxt)
    return -1


def _cells(raw, stride, start, goal):
    wall = bytearray(raw.translate(_WALL))
    wall.extend(b"\x01" * (stride + 1))
    size = len(wall)
    dist_a = [-1] * size
    dist_b = [-1] * size
    dist_a[start] = 0
    dist_b[goal] = 0
    front_a = [start]
    front_b = [goal]
    level_a = 0
    level_b = 0
    best = -1
    while front_a and front_b:
        if 0 <= best <= level_a + level_b:
            break
        if len(front_a) <= len(front_b):
            level_a += 1
            nxt = []
            append = nxt.append
            for cell in front_a:
                nb = cell - 1
                if not wall[nb] and dist_a[nb] < 0:
                    dist_a[nb] = level_a
                    append(nb)
                    other = dist_b[nb]
                    if other >= 0 and (best < 0 or level_a + other < best):
                        best = level_a + other
                nb = cell + 1
                if not wall[nb] and dist_a[nb] < 0:
                    dist_a[nb] = level_a
                    append(nb)
                    other = dist_b[nb]
                    if other >= 0 and (best < 0 or level_a + other < best):
                        best = level_a + other
                nb = cell - stride
                if nb >= 0 and not wall[nb] and dist_a[nb] < 0:
                    dist_a[nb] = level_a
                    append(nb)
                    other = dist_b[nb]
                    if other >= 0 and (best < 0 or level_a + other < best):
                        best = level_a + other
                nb = cell + stride
                if not wall[nb] and dist_a[nb] < 0:
                    dist_a[nb] = level_a
                    append(nb)
                    other = dist_b[nb]
                    if other >= 0 and (best < 0 or level_a + other < best):
                        best = level_a + other
            front_a = nxt
        else:
            level_b += 1
            nxt = []
            append = nxt.append
            for cell in front_b:
                nb = cell - 1
                if not wall[nb] and dist_b[nb] < 0:
                    dist_b[nb] = level_b
                    append(nb)
                    other = dist_a[nb]
                    if other >= 0 and (best < 0 or level_b + other < best):
                        best = level_b + other
                nb = cell + 1
                if not wall[nb] and dist_b[nb] < 0:
                    dist_b[nb] = level_b
                    append(nb)
                    other = dist_a[nb]
                    if other >= 0 and (best < 0 or level_b + other < best):
                        best = level_b + other
                nb = cell - stride
                if nb >= 0 and not wall[nb] and dist_b[nb] < 0:
                    dist_b[nb] = level_b
                    append(nb)
                    other = dist_a[nb]
                    if other >= 0 and (best < 0 or level_b + other < best):
                        best = level_b + other
                nb = cell + stride
                if not wall[nb] and dist_b[nb] < 0:
                    dist_b[nb] = level_b
                    append(nb)
                    other = dist_a[nb]
                    if other >= 0 and (best < 0 or level_b + other < best):
                        best = level_b + other
            front_b = nxt
    return best


def solve_maze(rows, cols):
    raw = b"#".join(rows)
    stride = cols + 1
    start = raw.find(b"S")
    goal = raw.find(b"E")
    open_mask = int(raw.translate(_BITS), 2)
    open_count = open_mask.bit_count()
    if open_count > 3000:
        up = (open_mask >> stride) & open_mask
        down = (open_mask << stride) & open_mask
        left = (open_mask >> 1) & open_mask
        right = (open_mask << 1) & open_mask
        junctions = (
            (up & down & left)
            | (up & down & right)
            | (up & left & right)
            | (down & left & right)
        ).bit_count()
        if junctions * 6 < open_count:
            return _cells(raw, stride, start, goal)
    top = len(raw) - 1
    answer = _bitboard(open_mask, stride, 1 << (top - start), 1 << (top - goal))
    if answer is None:
        return _cells(raw, stride, start, goal)
    return answer


def solve(data):
    toks = data.split()
    if not toks:
        return b""
    total = int(toks[0])
    pos = 1
    answers = []
    for _ in range(total):
        rows_n = int(toks[pos])
        cols = int(toks[pos + 1])
        pos += 2
        rows = toks[pos : pos + rows_n]
        pos += rows_n
        answers.append(str(solve_maze(rows, cols)))
    return ("\n".join(answers) + "\n").encode()


def main():
    try:
        names = os.listdir("/input")
    except OSError:
        names = []
    if names:
        name = names[0]
        with open("/input/" + name, "rb") as fh:
            data = fh.read()
        out = solve(data)
        stem = name[:-3] if name.endswith(".in") else name
        with open("/output/" + stem + ".out", "wb") as fh:
            fh.write(out)
    else:
        sys.stdout.buffer.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
