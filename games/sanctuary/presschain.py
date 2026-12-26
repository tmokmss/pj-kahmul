import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from presscycle import change, compact, rows, run, src


def link(z, t):
    return z[: 2 * t] + (bytes([0, 0, 0, 8]) if z[2 * t - 2] & 32 else b"") + z[21970:]


def trial(q):
    z = change(q)
    r = next(rows(run(z[: 2 * limit], False)))
    if r[16] != 501:
        return [0, r[15], q, r[:17]]
    t = next(r[0] for r in rows(run(z[: 2 * limit])) if r[1] == 82 and r[16] == 501)
    e = next(rows(run(link(z, t), False)))
    return [-e[1], e[2], q, r[:17], t, e[:15]]


if __name__ == "__main__":
    out = json.loads(Path("presstriple-search.json").read_text())
    layers = []
    with ThreadPoolExecutor(4) as pool:
        for level in range(4, 10):
            limit = out[0][4] - 1
            jobs = sorted(
                {
                    tuple(sorted([tuple(x) for x in p[2]] + [(i, d)]))
                    for p in out[:3]
                    if p[0] == -91
                    for i in range(10570, limit)
                    if src[2 * i] & 140 == 132 and all(x[0] != i for x in p[2])
                    for d in (0, 136)
                }
            )
            out = sorted(pool.map(trial, jobs))
            layers.append(out)
            Path("presschain-search.json").write_text(json.dumps(layers) + "\n")
            print(
                level,
                len(out),
                sum(r[0] < 0 for r in out),
                sum(r[0] == -91 for r in out),
                out[:1],
                flush=True,
            )
            if out[0][0] != -91:
                break
            Path(f"presschain{level}.txt").write_text(
                compact(link(change(out[0][2]), out[0][4]))
            )
