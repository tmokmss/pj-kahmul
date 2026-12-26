from pairleave import (
    Path,
    ThreadPoolExecutor,
    json,
    keyboard,
    leave,
    product,
    rows,
    run,
)

base = leave((133790, 0, 2))


def change(q):
    n, skip, start = q
    v = bytearray(base)
    for i in range(17390, 17390 + 6 * n, 6):
        v[2 * (i + 5)] |= 132
        v[2 * (i + 5) + 1] |= 128
    for i in range(17523, 17523 + 2 * skip, 2):
        v[2 * (i + 5)] &= 127
        v[2 * (i + 5) + 1] &= 127
    for i in range(17753, 17765):
        j = 2 * (i + 5)
        v[j] &= 127
        v[j + 1] &= 127
        if i >= start and (i - start) % 2 == 0:
            v[j] |= 128
            v[j + 1] |= 128
    assert keyboard(v) == v
    return bytes(v) + bytes(80)


def test(q):
    v = change(q)
    r = next(rows(run(v, False)))
    return [-r[1], r[2], q, r[:17]]


if __name__ == "__main__":
    jobs = list(product(range(21), [0, 1, 2, 3], range(17753, 17760)))
    with ThreadPoolExecutor(5) as pool:
        out = sorted(pool.map(test, jobs))
    print(len(jobs), sum(x[0] == -91 for x in out), out[:1])
    Path("paireyefire.json").write_text(json.dumps(out) + "\n")
