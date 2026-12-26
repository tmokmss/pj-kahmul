import os
from itertools import product

from wallomit import Path, ThreadPoolExecutor, base, json, keyboard, rows, run


def single(q):
    i, n, start, gap = q
    v = bytearray(base)
    for t in range(11124 - 2 * n, 11174):
        k = 2 * t
        if t == 11123:
            continue
        b = 128 * (t == i or (t >= start and (t - start) % gap == 0))
        v[k] = v[k] & 127 | b
        v[k + 1] = v[k + 1] & (125 if t == 11152 else 127) | b | 2 * (t == i + 1)
    assert keyboard(v) == v
    return bytes(v)


def test(q):
    v = single(q)
    r = next(rows(run(v[: 2 * 11190], False)))
    h = next(
        (
            int(x.split(",")[3])
            for x in r[-1].split(" |")
            if x.startswith("322,672,200,")
        ),
        None,
    )
    return [h, q, r[:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = [
        q
        for q in product(
            range(11124, 11138), range(10), range(11130, 11149, 3), [2, 3, 4]
        )
        if q[2] > q[0] + 1
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(pool.map(test, jobs))
    print(len(out), out[:1])
    Path("wallsingle.json").write_text(json.dumps(out) + "\n")
