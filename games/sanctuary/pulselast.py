from pulseduo import Path, ThreadPoolExecutor, compact, json, keyboard, rows, run, tweak
from pulseface import product

src = tweak((14893, 136))


def last(q):
    i, j, f, d = q
    z = bytearray(src)
    for k in range(14896, 14914):
        z[2 * k + 1] = (z[2 * k + 1] & 252) + (k == i) + 2 * (k == j)
        if k == f:
            z[2 * k] = (z[2 * k] & 112) | d
            z[2 * k + 1] = (z[2 * k + 1] & 127) | (d & 128)
    assert keyboard(z) == z
    return bytes(z)


def test(q):
    z = last(q)
    r = next(rows(run(z[: 2 * 14914], False)))
    if r[16] != 400:
        return
    e = next(rows(run(z, False)))
    return [-e[1], e[2], q, r[:17], e[:17]]


if __name__ == "__main__":
    jobs = [
        (i, j, f, d)
        for i, j in [(-1, -1), *[(k, k + 1) for k in range(14899, 14911)]]
        for f, d in product(range(14897, 14913), [0, 129, 130, 132])
    ]
    with ThreadPoolExecutor(4) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] == -91 for r in out), out[:1])
    Path("pulselast-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91:
        Path("pulselast.txt").write_text(compact(last(out[0][2])))
