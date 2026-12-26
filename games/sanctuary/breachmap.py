import json
from collections import deque
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

from run import encode, rows, run
from seamreach import cell, collide, grid, tiles


def section(job):
    col, speed, opened, origin = job
    terrain = bytearray(grid)
    for i, t in enumerate(grid):
        attr = tiles[t]
        if (attr == 5 and (i % 160 != col or opened)) or attr in (67, 68):
            terrain[i] = 0
    start = 32 * col + 56
    low = 32 * col - 28
    queue = deque([origin])
    seen = {origin}
    checked = [bytearray(160) for _ in range(530)]
    d = 2 * speed
    mark = bytes([1]) * (2 * d + 1)
    while queue:
        x, y = queue.popleft()
        for j in range(max(y - d, 0), min(y + d + 1, 511)):
            line = checked[j]
            offset = x - low + 20
            begin = line.find(0, offset - d, offset + d + 1)
            if begin < 0:
                continue
            for k in range(begin, offset + d + 1):
                if line[k]:
                    continue
                i = k + low - 20
                for u, v in collide(i, j, terrain):
                    if u <= low:
                        return [col, speed, opened, True, [x, y, i, j, u, v], len(seen)]
                    if u > start or v < 16 or v > 490 or (u, v) in seen:
                        continue
                    seen.add((u, v))
                    queue.append((u, v))
            line[offset - d : offset + d + 1] = mark
    return [col, speed, opened, False, min(x for x, y in seen) / 2, len(seen)]


if __name__ == "__main__":
    a = list(rows(run(encode(Path("salvosave.txt").read_text()))))
    jobs = []
    for x, i in [
        (103, 7924),
        (99, 8482),
        (54, 9466),
        (42, 9927),
        (23, 10671),
        (21, 10696),
    ]:
        origin = (cell(a[i][3]), cell(a[i][4]))
        jobs.extend((x, s or 3, s == 0, origin) for s in (0, 3, 5, 6, 7, 8))
    with ProcessPoolExecutor(4) as pool:
        out = list(pool.map(section, jobs))
    for x in (103, 99, 54, 42, 23, 21):
        print(x, [r[4] for r in out if r[0] == x])
    Path("breachmap.json").write_text(json.dumps(out) + "\n")
