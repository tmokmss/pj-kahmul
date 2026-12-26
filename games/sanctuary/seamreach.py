import json
from collections import deque
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from data import root
from run import encode, rows, run

# 偶数は整数px、奇数は隣り合う整数pxの間の511座標を表す。
tiles = (root / "Hell.pxa").read_bytes()
grid = (root / "Hell3.pxm").read_bytes()[8:]


def bounds(v):
    return v // 2 * 512 + v % 2, v // 2 * 512 + 511 * (v % 2)


def cell(v):
    return v // 512 * 2 + int(v % 512 != 0)


def collide(x, y, terrain=grid):
    col, row = x // 32, y // 32
    ys = {y}
    for a, b in [(col, row), (col + 1, row), (col, row + 1), (col + 1, row + 1)]:
        attr = tiles[terrain[160 * b + a]] if b < len(terrain) // 160 else 0
        if attr in (0, 64, 66):
            continue
        dx = x - 32 * a
        cy = 32 * b
        if attr in (5, 65, 67):
            if 10 < abs(dx) < 26:
                inside = {abs(v - cy) < 24 for v in ys}
                assert len(inside) == 1
                if True in inside:
                    x = 32 * a + (26 if dx > 0 else -26)
            if abs(x - 32 * a) < 20:
                ys = {
                    cy + (32 if v > cy else -32) if 16 < abs(v - cy) < 32 else v
                    for v in ys
                }
            continue
        assert attr in (80, 81, 82, 83, 84, 85, 86)
        if abs(dx) >= 16:
            continue
        slope = 1 if attr in (82, 83, 84, 85) else -1
        offset = {80: 12, 81: 4, 82: 4, 83: 12, 84: -12, 85: -4, 86: -4}[attr]
        ends = [cell((16 * b + offset) * 512 + slope * int(i / 2)) for i in bounds(dx)]
        op = min if attr >= 84 else max
        ys = {
            op(v, k) if (v < cy + 32 if attr >= 84 else v > cy - 32) else v
            for v in ys
            for k in range(min(ends), max(ends) + 1)
        }
    return [(x, v) for v in ys]


def reachable(sx, sy, initial):
    q = deque()
    seen = set()
    reached = set()

    def add(x, y):
        if (
            2376 * 2 <= x <= 2526 * 2
            and 96 * 2 <= y <= 248 * 2
            and (x, y) not in reached
        ):
            reached.add((x, y))
            q.append((x, y))

    for x in range(2376 * 2, 2526 * 2 + 1):
        add(x, 192)
    for y in range(192, 449):
        add(2376 * 2, y)
        add(2526 * 2, y)
    if initial:
        reached.update(initial)
        q = deque(initial)
    while q:
        x, y = q.popleft()
        dx, dy = (sx, sy) if not initial or (x, y) in initial else (3, 3)
        for i in range(x - dx * 2, x + dx * 2 + 1):
            for j in range(y - dy * 2, y + dy * 2 + 1):
                if (i, j) in seen:
                    continue
                seen.add((i, j))
                for u, v in collide(i, j):
                    add(u, v)
    return reached


if __name__ == "__main__":
    from seam import base

    report = {}
    inputs = {"best": encode(Path("carryfinal.txt").read_text())}
    for z in json.loads(Path("seam.json").read_text()):
        inputs[z[0]] = base + encode(z[4][-1])
    normal = None
    extended = None
    for sx, sy, count in [
        (3, 3, 0),
        (4, 4, 0),
        (5, 5, 0),
        (5, 3, 1),
        (3, 5, 1),
        (5, 5, 1),
        (5, 5, 2),
        (5, 5, 3),
        (5, 5, 4),
    ]:
        speed = f"{sx},{sy}" + (f"-limit-{count}" if count else "")
        r = reachable(sx, sy, extended if count > 1 else normal if count else None)
        if sx == sy == 5 and count:
            extended = r
        band = [abs(x - 4928) for x, y in r if abs(y - 320) < 10]
        data = {
            "cells": len(r),
            "closest_cell": min(band),
            "contact_cells": sum(v < 12 for v in band),
            "bottom_cell": max(y for x, y in r),
        }
        if sx == sy == 3:
            normal = r
            for name, b in inputs.items():
                points = [
                    (cell(v[3]), cell(v[4]))
                    for v in rows(run(b))
                    if v[1] == 82
                    and 2376 * 512 <= v[3] <= 2526 * 512
                    and v[4] >= 96 * 512
                ]
                assert points and set(points) <= r
                data[name] = len(points)
        print(speed, data, flush=True)
        report[speed] = data

    def check(seed):
        ps = [
            (cell(v[3]), cell(v[4]))
            for v in rows(run(inputs["best"][: 2 * 3650], seed=seed))
            if v[1] == 82 and 2376 * 512 <= v[3] <= 2526 * 512 and v[4] >= 96 * 512
        ]
        return seed, len(ps), sorted(set(ps) - normal)

    with ThreadPoolExecutor(6) as pool:
        obs = list(pool.map(check, range(173001, 173129)))
    print(
        sum(n > 0 for _, n, _ in obs),
        sum(n for _, n, _ in obs),
        sum(bool(d) for _, _, d in obs),
    )
    report["seeds"] = obs
    Path("seamreach.json").write_text(json.dumps(report) + "\n")
