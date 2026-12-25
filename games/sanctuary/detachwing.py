import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from detachjump import route
from detachrise import encode, keyboard, rows, run, skip
from select_run import compact

v = encode(Path("detach.txt").read_text())
starts = json.loads(Path("detachjump.json").read_text())


def setup(i):
    c = starts[i]
    return route(c[-1])[: 2 * c[3]] + v[4622:5102]


def flight(w, h, n):
    return w + keyboard(encode("rj")) * h + encode("r") + skip(n)


def land(b):
    a = list(rows(run(b + encode("r65"))))
    for r in a[len(b) // 2 :]:
        if r[7] < 40:
            return
        if r[10] & 8 or r[3] >= 2399 * 512:
            return r[:11], b + encode("r") * (r[0] - len(b) // 2)


def extend(x):
    (r, b, c), h, n = x
    result = land(flight(b, h, n))
    if result:
        p, w = result
        if p[3] >= r[3] + 80 * 512:
            return p, w, c + [(h, n)]


def beam(seq):
    seen = set()
    for r, b, c in sorted(seq, key=lambda z: (z[0][2] - z[0][3] / 1535, -z[0][3])):
        k = r[3] // 4096, r[4] // 4096, r[2] // 4
        if k in seen:
            continue
        seen.add(k)
        yield r, b, c
        if len(seen) >= 12:
            break


if __name__ == "__main__":
    group = [([0] * 11, setup(i), [i]) for i in range(2)]
    allsteps = []
    with ThreadPoolExecutor(6) as pool:
        for j in range(7):
            jobs = [
                (s, h, n)
                for s in group
                for h in [1, 3, 8, 15, 23]
                for n in range(14, 51, 4)
            ]
            out = list(filter(None, pool.map(extend, jobs)))
            group = list(beam(out))
            print(
                j,
                len(jobs),
                len(out),
                [(r[2], r[3] // 512, r[4] // 512) for r, b, c in group],
                flush=True,
            )
            allsteps.append([[r, c] for r, b, c in group])
            Path("detachwing.json").write_text(json.dumps(allsteps) + "\n")
            if not group:
                break
            for i, (r, b, c) in enumerate(group):
                Path(f".local/wing{j}-{i}.txt").write_text(compact(b))
            if max(r[3] for r, b, c in group) >= 2399 * 512:
                break
