import json
from collections import deque
from pathlib import Path

from crownshort import candidate, rows, run
from data import root
from seamreach import cell, collide, tiles


def flood(start):
    m = (root / "Hell1.pxm").read_bytes()
    assert m[4:8] == bytes((21, 0, 100, 0))
    grid = bytearray(160 * 101)
    for i, t in enumerate(m[8:]):
        grid[160 * (i // 21) + i % 21] = 0 if tiles[t] == 1 else t
    seen = [bytearray(672) for _ in range(3200)]
    q = deque([start])
    dist = {start: 0}
    last = {}
    while q:
        x, y = q.popleft()
        for j in range(y - 6, y + 7):
            row = seen[j]
            i = row.find(0, x - 6, x + 7)
            if i < 0:
                continue
            for k in range(i, x + 7):
                if row[k]:
                    continue
                for p in collide(k, j, grid):
                    if p not in dist:
                        assert 7 <= p[0] < 665 and 7 <= p[1] < 3193
                        dist[p] = dist[x, y] + 1
                        last[p] = (x, y)
                        q.append(p)
            row[x - 6 : x + 7] = bytes([1]) * 13
    return dist, last


if __name__ == "__main__":
    a = [r for r in rows(run(candidate(836352)[:4300])) if r[1] == 80 and r[0] >= 215]
    path = {r[2]: (cell(r[3]), cell(r[4])) for r in a}
    d, parent = flood(path[0])
    missing = [(i, p, d.get(p)) for i, p in path.items() if d.get(p, 10000) > i]
    p = path[759]
    route = [p]
    while p in parent:
        p = parent[p]
        route.append(p)
    route.reverse()
    print(len(d), len(missing), missing[:3], len(route) - 1)
    print([(i, i - d[p]) for i, p in path.items() if i % 50 == 0 and p in d])
    Path("crownshaft.json").write_text(
        json.dumps(
            {
                "missing": missing,
                "route": route,
                "times": [[i, p, d.get(p)] for i, p in path.items()],
            }
        )
        + "\n"
    )
