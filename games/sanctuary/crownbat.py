from collections import Counter

from crownshift import (
    Path,
    ThreadPoolExecutor,
    json,
    product,
    rows,
    run,
    shift,
    sources,
)


def adjust(c):
    k, t, n, way = c
    b = shift((k, 0, 1, 1))
    start = sources[k][2][0]
    for i in range(start + t, start + t + n):
        j = 2 * i
        fire = 128 if way and (i - start - t) % 2 == 0 else 0
        b[j] = (b[j] & 115) | way | fire
        b[j + 1] = (b[j + 1] & 127) | fire
    return b, start


def test(c):
    b, start = adjust(c)
    p = next(rows(run(b[: 2 * (start + 872)], False)))
    if p[7] != 18 or p[16] != 312:
        return
    r = next(rows(run(b, False)))
    return [-r[1], r[2], c, p[:15], r[:19]]


if __name__ == "__main__":
    jobs = list(product([0, 1], range(14, 340, 5), [2, 6, 10, 16, 30, 46], [0, 4, 8]))
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), Counter(r[0] for r in out), out[:1])
    Path("crownbat-search.json").write_text(json.dumps(out) + "\n")
