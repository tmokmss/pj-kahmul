from itertools import product

from slopeblastfire import Path, ThreadPoolExecutor, json, keyboard, rows, run, splice

cases = sorted(
    (v[2] for v in json.loads(Path("slopeblastfire-search.json").read_text())),
    key=lambda a: (a[0], abs(a[1] - 810076)),
)


def wall(c):
    k, shift, gap, hold = c
    g = cases[k][0] - 7462
    v = bytearray(splice(cases[k]))
    for t in range(7533, 7591):
        j = 7539 + shift
        if j <= t < j + hold or j + hold + gap <= t:
            v[2 * (t + g)] |= 64
        else:
            v[2 * (t + g)] &= 191
            v[2 * (t + g) + 1] &= 191
    return keyboard(v)


def test(c):
    b = wall(c)
    g = len(b) // 2 - 14988
    p = next(rows(run(b[: 2 * (7625 + g)], False)))
    if p[4] <= 170 * 512 or p[3] < 1776 * 512:
        return
    r = next(rows(run(b, False)))
    return [-r[1], r[2], c, p[:15], r[:15]]


if __name__ == "__main__":
    jobs = list(product(range(0, 96, 4), range(-5, 5), [1, 2], [1, 2, 3, 4]))
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:1])
    Path("slopeblastwall-search.json").write_text(json.dumps(out) + "\n")
