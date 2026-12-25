from itertools import product

from ballosreverse import (
    Path,
    ThreadPoolExecutor,
    aim,
    json,
    keyboard,
    rows,
    run,
    selected,
)

cases = json.loads(Path("ballosreverse-search.json").read_text())


def align(c):
    k, shift, start, n = c
    t, shots, _ = cases[k]
    g = 300 - t
    v = aim(shots) + selected[2 * 12922 : 2 * 12927] + selected[2 * (12927 + g) :]
    if shift:
        for i in [12927, 12928, 12931]:
            v[2 * i] |= 2
    for i in range(start - g, start - g + n):
        v[2 * i] |= 4
        if (i - start + g) % 2 == 0:
            v[2 * i] |= 128
            v[2 * i + 1] |= 128
    assert keyboard(v) == v
    return v + bytes(120)


def test(c):
    v = align(c)
    p = next(rows(run(v, False)))
    return [-p[1], -p[16], p[2], c, p[:19]]


if __name__ == "__main__":
    jobs = list(product([0, 1, 5], [0, 1], range(13080, 13201, 20), range(0, 80, 2)))
    with ThreadPoolExecutor(4) as pool:
        out = sorted(pool.map(test, jobs))
    print(
        len(out),
        sum(r[0] == -91 for r in out),
        sum(r[4][16] >= 400 for r in out),
        out[:1],
    )
    Path("ballosalign-search.json").write_text(json.dumps(out) + "\n")
