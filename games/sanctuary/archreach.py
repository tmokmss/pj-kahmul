import json
import os
from collections import deque
from pathlib import Path

from archverify import best
from run import rows, run
from seamreach import cell, collide, grid, tiles
from snakeangle import trajectory


def flood(speed, terrain):
    queue = deque((3840, y) for y in range(32, 481))
    reached = set(queue)
    seen = [bytearray(4096) for _ in range(550)]
    d = speed * 2
    mark = b"\1" * (2 * d + 1)
    while queue:
        x, y = queue.popleft()
        for j in range(y - d, y + d + 1):
            row = seen[j]
            i = row.find(0, x - d, x + d + 1)
            if i < 0:
                continue
            for k in range(i, x + d + 1):
                if row[k]:
                    continue
                for u, v in collide(k, j, terrain):
                    if u > 3840 or (u, v) in reached:
                        continue
                    reached.add((u, v))
                    if u > 3000 and 24 <= v <= 480:
                        queue.append((u, v))
            row[x - d : x + d + 1] = mark
    return reached


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    a = list(rows(run(best[: 2 * 7750])))
    opened = next(
        t[2] for t in a if t[1] == 82 and t[2] > 1800 and "|322,1648," not in t[-1]
    )
    actual = [t for t in a if t[1] == 82 and t[2] < opened and t[3] <= 1920 * 512]
    path = list(trajectory(3))
    drift = max(abs(y) for _, y in path)
    down = 1584 + 16 + 3 + drift
    left = 1584 + 16 + 6 + path[-1][0]
    lower = 200 - 16 - 2 - drift
    result = []
    for clear in (False, True):
        terrain = bytearray(grid)
        if clear:
            for i, tile in enumerate(grid):
                if tiles[tile] == 67 or (i % 160 == 112 and i // 160 in (8, 9)):
                    terrain[i] = 0
        for speed in (3, 5):
            area = flood(speed, terrain)
            missing = [r[0] for r in actual if (cell(r[3]), cell(r[4])) not in area]
            row = [
                clear,
                speed,
                len(area),
                min(x for x, y in area) / 2,
                max(y for x, y in area if x <= 2 * left) / 2,
                min(x for x, y in area if y >= 2 * lower) / 2,
                sum(
                    x < 2 * down or (x <= 2 * left and y >= 2 * lower) for x, y in area
                ),
                missing,
            ]
            print(row[:7], len(missing), flush=True)
            result.append(row)
    Path("archreach.json").write_text(
        json.dumps(
            {
                "opened": opened,
                "samples": len(actual),
                "down": down,
                "left": left,
                "lower": lower,
                "cases": result,
            }
        )
        + "\n"
    )
