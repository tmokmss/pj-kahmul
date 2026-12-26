from itertools import product

from shelffuel import Path, ThreadPoolExecutor, fast, json, keyboard, rows, run


def plunge(q):
    stop, reverse, dive = q
    v = bytearray(fast)
    for i in range(13150, 13210):
        v[2 * i] = v[2 * i] & 128 | (2 if i < stop else 1 if i >= reverse else 0)
        v[2 * i + 1] &= 128
    v[2 * dive : 2 * dive + 2] = bytes((72, 64))
    assert keyboard(v) == v
    return v


def test(q):
    v = plunge(q)
    p = next(rows(run(v[: 2 * 13209], False)))
    if p[7] == 0 or p[4] < 224 * 512:
        return
    return [-p[22], -p[4], p[3], q, p[:19]]


if __name__ == "__main__":
    assert plunge((13162, 13185, 13207)) == fast
    jobs = list(product(range(13157, 13173), range(13173, 13190), range(13198, 13208)))
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] == -7 for r in out), out[:2])
    Path("pressplunge.json").write_text(json.dumps(out[:50]) + "\n")
