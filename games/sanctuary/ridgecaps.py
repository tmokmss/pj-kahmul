from ridgeprime import (
    Path,
    ThreadPoolExecutor,
    base,
    compact,
    json,
    keyboard,
    product,
    rows,
    run,
)


def tune(q):
    i, s, end = q
    z = bytearray(base)
    for k in range(9133, 9162):
        x = 1 + 64 * (k < end) + 128 * (k in (s + 4, s + 8))
        z[2 * k : 2 * k + 2] = bytes([x, (x & 192) + (k == s)])
    if i:
        z[2 * i] &= 127
        z[2 * i + 1] &= 127
    assert keyboard(z) == z
    return bytes(z)


def test(q):
    z = tune(q)
    p = next(rows(run(z[:18362], False)))
    if p[11:13] != [10, 3] or p[7] < 47:
        return
    r = next(rows(run(z, False)))
    return [-r[1], r[2], q, p[:15], r[:17]]


if __name__ == "__main__":
    assert tune((0, 9133, 9153)) == base
    jobs = list(
        product(
            [0] + [i for i in range(9070, 9133) if base[2 * i] & 128],
            range(9133, 9139),
            range(9149, 9158),
        )
    )
    with ThreadPoolExecutor(4) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] == -91 for r in out), out[:1])
    Path("ridgecaps-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91:
        Path("ridgecaps.txt").write_text(compact(tune(out[0][2])))
