from ballosalign import (
    Path,
    ThreadPoolExecutor,
    align,
    json,
    keyboard,
    product,
    rows,
    run,
)
from select_run import compact

good = {}
for stage, _, score, c, p in json.loads(Path("ballosalign-search.json").read_text()):
    if stage == -91 and c[0] not in good:
        good[c[0]] = c


def last(c):
    k, t, n = c
    b = align(good[k])
    for i in range(t, t + n):
        b[i * 2] = b[i * 2] & 115 | 4
        b[i * 2 + 1] &= 127
        if (i - t) % 2 == 0:
            b[i * 2] |= 128
            b[i * 2 + 1] |= 128
    assert keyboard(b) == b
    return b


def test(c):
    p = next(rows(run(last(c), False)))
    return [-p[1], p[2], c, p[:15]]


if __name__ == "__main__":
    jobs = list(product(good, range(14252, 14361, 20), range(0, 122, 2)))
    with ThreadPoolExecutor(4) as pool:
        out = sorted(pool.map(test, jobs))
    print(len(jobs), sum(r[0] == -91 for r in out), out[:1], good)
    Path("balloslast-search.json").write_text(json.dumps(out) + "\n")
    b = last(out[0][2])
    j = next(p[0] for p in rows(run(b)) if p[1] == 91)
    Path("balloslast.txt").write_text(compact(b[: 2 * j]))
