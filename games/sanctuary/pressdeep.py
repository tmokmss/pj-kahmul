import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from presschain import change, compact, link, rows, run, src
from pressstock import a


def carry(z, t, keys):
    v = bytearray(link(z, t))
    for i, d in keys:
        v[2 * (t + i) + 1] |= d
    return bytes(v)


def test(q):
    z = change(q)
    r = next(rows(run(z[: 2 * limit], False)))
    if r[16] != 501:
        return [0, r[15], q, r[:17]]
    h = next(r for r in rows(run(z[: 2 * limit])) if r[1] == 82 and r[16] == 501)
    t = h[0]
    trials = (
        [[], [(0, 1), (2, 2)], [(0, 1), (32, 2)], [(0, 1), (34, 2)]]
        if h[11] == 12
        else [[(0, 2)], [(32, 2)], [(34, 2)]]
    )
    for keys in trials:
        e = next(rows(run(carry(z, t, keys), False)))
        if e[1] == 91:
            break
    return [-e[1], e[2], q, h[:17], t, keys, e[:15]]


if __name__ == "__main__":
    parents = [a[5], a[6], a[7]]
    layers = []
    with ThreadPoolExecutor(4) as pool:
        for level in range(8, 15):
            limit = parents[0][4] - 1
            jobs = sorted(
                {
                    tuple(sorted([tuple(x) for x in p[2]] + [(i, d)]))
                    for p in parents
                    for i in range(10570, limit)
                    if src[2 * i] & 140 == 132 and all(x[0] != i for x in p[2])
                    for d in (0, 136)
                }
            )
            out = sorted(pool.map(test, jobs))
            layers.append(out)
            Path("pressdeep-search.json").write_text(json.dumps(layers) + "\n")
            print(
                level,
                len(out),
                sum(r[0] < 0 for r in out),
                sum(r[0] == -91 for r in out),
                out[:1],
                flush=True,
            )
            parents = sorted((p for p in out if p[0] < 0), key=lambda p: p[4])[:3]
            if not parents:
                break
            if out[0][0] == -91 and out[0][1] < 5845:
                p = out[0]
                Path(f"pressdeep{level}.txt").write_text(
                    compact(carry(change(p[2]), p[4], p[5]))
                )
