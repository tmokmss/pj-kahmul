from collections import deque

from seamreach import cell, collide, grid, tiles
from slopedrop import Path, json, rows, run, selected


def flood(dx, dy, terrain):
    start = {(3240, y) for y in range(96, 321)}
    queue = deque(start)
    seen = set()
    while queue:
        x, y = queue.popleft()
        for i in range(x - 2 * dx, x + 2 * dx + 1):
            for j in range(y - 2 * dy, y + 2 * dy + 1):
                if (i, j) in seen:
                    continue
                seen.add((i, j))
                for u, v in collide(i, j, terrain):
                    if u > 3240 or (u, v) in start:
                        continue
                    start.add((u, v))
                    if u > 3014 and 32 <= v < 384:
                        queue.append((u, v))
    return start


def inspect(case):
    from slopedrop import drop

    a = list(rows(run(drop(case)).split("@ 7433 ", 1)[1]))
    assert a[0][0] == 7434 and a[-1][0] == 7537
    inside = [p for p in a if p[3] <= 1620 * 512]
    outside = [p[:10] for p in inside if (cell(p[3]), cell(p[4])) not in normal]
    return [
        case,
        len(inside),
        min(r[3] for r in inside),
        max(r[4] for r in inside),
        outside,
    ]


if __name__ == "__main__":
    assert all(tiles[grid[y * 160 + 103]] == 5 for y in (3, 4))
    tileset = bytearray(grid)
    for y in (3, 4):
        tileset[y * 160 + 103] = 0
    out = {}
    runs = list(rows(run(selected[: 2 * 7537])))[7434:]
    for dx, dy in [(3, 3), (4, 4), (5, 5), (6, 6), (7, 7), (8, 3), (3, 8), (8, 8)]:
        cells = flood(dx, dy, tileset)
        if dx == dy == 3:
            normal = cells
        a = [
            r[0]
            for r in runs
            if r[3] <= 1620 * 512 and (cell(r[3]), cell(r[4])) not in cells
        ]
        out[f"{dx},{dy}"] = [
            len(cells),
            min(x for x, y in cells),
            max(y for x, y in cells),
            sum(x <= 3014 for x, y in cells),
            sum(y >= 384 for x, y in cells),
            a,
        ]
        print(dx, dy, out[f"{dx},{dy}"], flush=True)
    Path("upperreach.json").write_text(json.dumps(out) + "\n")
    from concurrent.futures import ThreadPoolExecutor

    cases = [c for y, x, c, p in json.loads(Path("slopedrop-search.json").read_text())]
    with ThreadPoolExecutor(5) as pool:
        checks = list(pool.map(inspect, cases))
    print(
        len(checks),
        sum(r[1] for r in checks),
        min(r[2] for r in checks),
        max(r[3] for r in checks),
        sum(len(r[4]) for r in checks),
    )
    Path("uppercheck.json").write_text(json.dumps(checks) + "\n")
