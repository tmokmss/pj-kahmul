from detach import (
    Path,
    ThreadPoolExecutor,
    encode,
    json,
    keyboard,
    off,
    on,
    product,
    rows,
    run,
)
from select_run import compact

base = encode(Path("hammerdrum.txt").read_text())


def floatshot(c):
    i, j, k, n = c
    b = bytearray(base[: 2 * i])
    for t in range(i, 10348):
        v, w = base[2 * t : 2 * t + 2]
        if t in (i, j):
            v |= 32
        if i < t < k:
            v &= 191
            w &= 191
        if k <= t < k + n:
            v |= 64
            w |= 64
        b += keyboard(bytes([v, w]))
        if t == i:
            b += off
        if t == j:
            b += on
    return b + base[20696:20856]


def test(c):
    b = floatshot(c)
    r = next(rows(run(b, False)))
    if r[7] != 24 or r[16] != 501:
        return
    q = next(p for p in rows(run(b)) if p[16] == 501)
    z = b[: 2 * q[0]] + base[20858:] + bytes(80)
    p = next(rows(run(z, False)))
    return [-p[1], p[2], c, q[:17], p[:17]]


if __name__ == "__main__":
    jobs = [
        (i, j, j + d, n)
        for i, j, d, n in product(
            range(10286, 10306), range(10294, 10314), [1, 2], [26, 34, 46, 55]
        )
        if j >= i + 2
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] == -91 for r in out), out[:1])
    Path("hammerfloat-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91:
        _, _, c, q, _ = out[0]
        z = floatshot(c)[: 2 * q[0]] + base[20858:] + bytes(80)
        assert keyboard(z) == z
        end = next(r[0] for r in rows(run(z)) if r[1] == 91)
        Path("hammerfloat.txt").write_text(compact(z[: 2 * end]))
