from itertools import product

from shortjoin import (
    Path,
    ThreadPoolExecutor,
    base,
    compact,
    cut,
    json,
    keyboard,
    rows,
    run,
)

sources = [cut(([7799, 7, 15, 1], 5, 5, 3)), cut(([7800, 7, 15, 1], 4, 4, 3))]


def aim(q):
    k, t, n, mode = q
    b = bytearray(sources[k])
    for i in range(t - 3, t - 3 + n):
        if b[2 * i] & 32:
            continue
        b[2 * i] &= 127
        b[2 * i + 1] &= 127
        if mode and (i - t) % 2 == 0:
            b[2 * i] |= 128
            b[2 * i + 1] |= 128
    return bytes(b)


def test(q):
    b = aim(q)
    r = next(rows(run(b[: 2 * 8910], False)))
    if r[3:9] != target[3:9]:
        return
    a = next(rows(run(b, False)))
    return [-a[1], a[2], q, a[:15]]


if __name__ == "__main__":
    target = next(rows(run(base[: 2 * 8913], False)))
    jobs = list(
        product(
            range(2),
            list(range(8350, 8410, 2))
            + list(range(8615, 8647))
            + list(range(8867, 8896)),
            [1, 3, 5, 8, 12],
            [0, 1],
        )
    )
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] == -91 for r in out), out[:1])
    Path("shortmesa-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91:
        b = aim(out[0][2])
        assert keyboard(b) == b
        Path("shortmesa.txt").write_text(compact(b))
