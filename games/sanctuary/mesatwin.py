from itertools import product

from pairedcoast import (
    Path,
    ThreadPoolExecutor,
    compact,
    json,
    keyboard,
    rows,
    run,
    shorten,
)


def edit(q):
    c, g, i, j = q
    b = bytearray(shorten((c, g)))
    for k in {9780, 9802, i, j}:
        m = 2 * (k - g)
        b[m] = (b[m] & 127) + 128 * (k in (i, j))
        b[m + 1] = (b[m + 1] & 127) + 128 * (k in (i, j))
    return bytes(b)


def test(q):
    v = edit(q)
    r = next(rows(run(v, False)))
    if r[1] == 82 and r[2] > 3650:
        return
    return [-r[1], r[2], q, r[:17]]


if __name__ == "__main__":
    jobs = list(
        product(
            [(9121, 9139, 9151, 4), (9121, 9149, 9153, 4)],
            range(3, 8),
            range(9771, 9793),
            range(9797, 9811),
        )
    )
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] == -91 for r in out), out[:1])
    Path("mesatwin-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91:
        v = edit(out[0][2])
        assert keyboard(v) == v
        Path("mesatwin.txt").write_text(compact(v))
