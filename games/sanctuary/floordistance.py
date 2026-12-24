import json
import struct
from collections import deque

from run import Path, encode, root, rows, run


def measure(stage, trace, closed=()):
    b = (root / (stage + ".pxm")).read_bytes()
    w, h = struct.unpack("<HH", b[4:8])
    tiles = (root / "Hell.pxa").read_bytes()
    walls = {
        (i % w, i // w) for i, t in enumerate(b[8 : 8 + w * h]) if tiles[t] == 0x41
    }
    if stage == "Hell3":
        for x, y, _, _, npc, flags in struct.iter_unpack(
            "<6H", (root / "Hell3.pxe").read_bytes()[8:]
        ):
            if npc == 322 and (x, y) in closed:
                walls.update([(x, y), (x, y + 1)])
            elif npc == 322:
                walls.discard((x, y))
                walls.discard((x + 1, y) if flags & 4096 else (x, y + 1))

    def allowed(x, y):
        return any(
            (i, j) not in walls
            for i in ((3 * x + 8) // 16, (3 * x + 10) // 16)
            for j in ((3 * y + 8) // 16, (3 * y + 10) // 16)
        )

    path = [(r[3] // 1536, r[4] // 1536) for r in trace]
    violations = [
        r[0]
        for r, (x, y), (u, v) in zip(trace[1:], path, path[1:])
        if max(abs(x - u), abs(y - v)) > 1 or not allowed(u, v)
    ]
    uncounted = sum(
        p != q and r[2] == s[2] for p, q, r, s in zip(path, path[1:], trace, trace[1:])
    )
    todo = deque([(path[0], 0)])
    seen = {path[0]}
    while todo:
        p, d = todo.popleft()
        if p == path[-1]:
            return {
                "from": trace[0][0],
                "to": trace[-1][0],
                "ticks": trace[-1][2] - trace[0][2],
                "model_updates": d,
                "uncounted_steps": uncounted,
                "violations": violations,
            }
        x, y = p
        for u in (x - 1, x, x + 1):
            for v in (y - 1, y, y + 1):
                if (u, v) not in seen and 0 <= u * 3 < w * 16 and 0 <= v * 3 < h * 16:
                    seen.add((u, v))
                    if allowed(u, v):
                        todo.append(((u, v), d + 1))
    return None


if __name__ == "__main__":
    a = list(rows(run(encode(Path("divejoin.txt").read_text()))))
    result = {}
    for stage, m in [("Hell1", 80), ("Hell2", 81), ("Hell3", 82)]:
        q = [r[0] for r in a if r[1] == m and r[2] > a[r[0] - 1][2]]
        result[stage] = measure(stage, a[q[0] - 1 : q[-1] + 1])
    Path("floordistance.json").write_text(json.dumps(result, indent=2) + "\n")
    for k, z in result.items():
        print(k, list(z.values())[:-1], len(z["violations"]), z["violations"][:4])
    gates = {}
    for x, y, _, _, npc, _ in struct.iter_unpack(
        "<6H", (root / "Hell3.pxe").read_bytes()[8:]
    ):
        if npc == 322:
            z = measure("Hell3", a[q[0] - 1 : q[-1] + 1], [(x, y)])
            gates[f"{x},{y}"] = z["model_updates"] if z else None
    for blocked in [
        [(42, 12), (42, 8), (42, 2)],
        [(42, 12), (66, 2)],
        [(42, 12), (42, 8)],
    ]:
        z = measure("Hell3", a[q[0] - 1 : q[-1] + 1], blocked)
        gates[str(blocked)] = z["model_updates"] if z else None
    print(gates)
    Path("gates.json").write_text(json.dumps(gates, indent=2) + "\n")
