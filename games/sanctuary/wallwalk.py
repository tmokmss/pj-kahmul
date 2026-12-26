from itertools import product

from wallswap import Path, ThreadPoolExecutor, json, keyboard, rows, run, swap, wall

base = swap((12825, 12829))


def walk(q):
    start, end, back = q
    v = bytearray(base)
    for i in range(13164, 13234):
        v[2 * i] = v[2 * i] & 252 | 2 * (start <= i < end) | (i >= back)
    assert keyboard(v) == v
    return bytes(v)


def test(q):
    v = walk(q)
    r = next(rows(run(v[: 2 * 13319], False)))
    if r[1] != 85 or r[7] < 22:
        return
    a = list(rows(run(v[: 2 * 13319])))
    k = next(p[0] for p in a if p[1] == 85)
    w = v[: 2 * k] + wall[2 * 13320 :]
    assert keyboard(w) == w
    e = next(rows(run(w, False)))
    return [-e[1], e[2], q, k, e[:17]]


if __name__ == "__main__":
    jobs = list(product(range(13167, 13175), range(13208, 13217), range(13220, 13232)))
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(t[0] == -91 for t in out), out[:1])
    Path("wallwalk.json").write_text(json.dumps(out) + "\n")
