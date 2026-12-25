import heapq
import json
import os
import struct

from run import Path, encode, root, rows, run


def solve(trace, directional, through=None, muzzle=24):
    pxm = (root / "Hell3.pxm").read_bytes()
    w, h = struct.unpack("<HH", pxm[4:8])
    attr = (root / "Hell.pxa").read_bytes()
    walls = {(i % w, i // w) for i, t in enumerate(pxm[8 : 8 + w * h]) if attr[t] == 65}
    gates = [
        (x, y)
        for x, y, _, _, kind, _ in struct.iter_unpack(
            "<6H", (root / "Hell3.pxe").read_bytes()[8:]
        )
        if kind == 322
    ]
    cells = {p: g for g in gates for p in (g, (g[0], g[1] + 1))}
    free = {}
    for x in range((16 * w + 2) // 3):
        for y in range((16 * h + 2) // 3):
            tiles = {
                (i, j)
                for i in ((3 * x + 8) // 16, (3 * x + 10) // 16)
                for j in ((3 * y + 8) // 16, (3 * y + 10) // 16)
            } - walls
            if tiles:
                free[x, y] = [cells.get(tile) for tile in tiles]
    start = trace[0][3] // 1536, trace[0][4] // 1536
    end = trace[-1][3] // 1536, trace[-1][4] // 1536
    opens = {g: 0 for g in gates}
    targets = {}
    for gx, gy in gates:
        costs = {}
        for x, y in free:
            dx, dy = abs(x * 3 - 16 * gx), abs(y * 3 - 16 * gy - 8)
            if max(dx, dy) <= 423 and (not directional or min(dx, dy) <= 51):
                if through is not None:
                    if min(dx, dy) > 27:
                        continue
                    if max(dx, dy) > through:
                        horizontal = dx >= dy
                        start_px, end_px = (
                            (x * 3, gx * 16) if horizontal else (y * 3, gy * 16 + 8)
                        )
                        # 壁の中心までの距離に換算。壁の半幅8pxから区画内のずれ2pxを引く。
                        margin = muzzle - 6
                        lo, hi = (
                            (start_px + margin, end_px - 24)
                            if start_px < end_px
                            else (end_px + 24, start_px - margin)
                        )
                        center = gy * 16 + 8 if horizontal else gx * 16
                        if not any(
                            all(
                                ((i, j) if horizontal else (j, i)) not in walls
                                for i in range(lo // 16 + 1, (hi + 15) // 16)
                            )
                            for j in range(
                                (center - 24 + 15) // 16, (center + 24) // 16 + 1
                            )
                        ):
                            continue
                costs[x, y] = max(0, (max(dx, dy) - 51) // 10) if directional else 0
        targets[gx, gy] = costs
    history = []
    for _ in range(len(gates) + 2):
        times = {start: 0}
        q = [(0, start)]
        unlock = {p: min(opens.get(g, 0) for g in gs) for p, gs in free.items()}
        while q:
            d, p = heapq.heappop(q)
            if times[p] != d:
                continue
            x, y = p
            for i in (x - 1, x, x + 1):
                for j in (y - 1, y, y + 1):
                    v = i, j
                    if v not in free:
                        continue
                    t = max(unlock[v], d + 1)
                    if t < times.get(v, 100000):
                        times[v] = t
                        heapq.heappush(q, (t, v))
        history.append(times[end])
        new = {
            g: 250
            + min(times[v] + cost for v, cost in targets[g].items() if v in times)
            for g in gates
        }
        if new == opens:
            break
        opens = new
    else:
        raise RuntimeError("no convergence")
    first = trace[0][2]
    hits = {}
    for r in trace:
        for s in r[-1].split("|"):
            if s.startswith("322,") and s.strip().endswith(",2"):
                x, y = map(int, s.split(",")[1:3])
                hits.setdefault((x // 16, y // 16), r[2] - first)
    diff = [
        r[0]
        for r in trace
        if times.get((r[3] // 1536, r[4] // 1536), 100000) > r[2] - first
    ]
    return {
        "history": history,
        "actual": trace[-1][2] - first,
        "violations": diff,
        "gates": [[g, opens[g] - 250, hits.get(g)] for g in gates],
    }


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    a = list(rows(run(encode(Path("risefree.txt").read_text()))))
    start = next(r[0] - 1 for r in a if r[1] == 82 and r[2] > a[r[0] - 1][2])
    end = next(r[0] for r in a if r[1] == 82 and r[16] == 101)
    results = {}
    for directional, name in [(False, "square"), (True, "directional")]:
        res = solve(a[start : end + 1], directional)
        results[name] = res
        print(name, res["history"], res["actual"], len(res["violations"]), res["gates"])
    Path("gateclock.json").write_text(json.dumps(results) + "\n")
