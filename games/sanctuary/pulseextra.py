from pulseduo import Path, ThreadPoolExecutor, compact, json, keyboard, rows, run, src
from pulseface import encode, product


def extra(q):
    i, d, j, e = q
    z = bytearray(src)
    z[2 * j] = (z[2 * j] & 115) | e
    z[2 * j + 1] = (z[2 * j + 1] & 127) | (e & 128)
    z[2 * i] = (z[2 * i] & 115) | 160 | d
    z[2 * i + 1] |= 144
    v = z[: 2 * i + 2] + encode(". e") + z[2 * i + 2 :]
    assert keyboard(v) == v
    return bytes(v)


def test(q):
    z = extra(q)
    r = next(rows(run(z[: 2 * 14916], False)))
    if r[16] != 400:
        return
    e = next(rows(run(z, False)))
    return [-e[1], e[2], q, r[:17], e[:17]]


if __name__ == "__main__":
    jobs = [
        (i, d, j, e)
        for i, d, j, e in product(
            range(14880, 14896), [0, 4, 8], range(14885, 14896), [128, 132, 136]
        )
        if i != j and not src[2 * i] & 128
    ]
    with ThreadPoolExecutor(4) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] == -91 for r in out), out[:1])
    Path("pulseextra-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91:
        Path("pulseextra.txt").write_text(compact(extra(out[0][2])))
