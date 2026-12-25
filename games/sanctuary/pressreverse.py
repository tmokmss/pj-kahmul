from itertools import combinations

from presscurlylink import (
    Path,
    ThreadPoolExecutor,
    compact,
    current,
    json,
    keyboard,
    rows,
    run,
)


def reverse(c):
    b = bytearray(current[: 2 * 9980])
    for t in c:
        b[2 * t] = b[2 * t] & 251 | 8
    return b


def test(c):
    b = reverse(c)
    p = next(rows(run(b, False)))
    if p[16] != 501 or p[7] != 24:
        return
    a = rows(run(b).split("@ 9920 ", 1)[1])
    t = next(r[0] for r in a if r[16] == 501)
    if t >= 9980:
        return
    v = b[: 2 * t] + current[2 * 9982 :] + bytes(120)
    assert keyboard(v) == v
    r = next(rows(run(v, False)))
    return [-r[1], r[2], t, c, r[:15]]


if __name__ == "__main__":
    jobs = [
        (9942, *c)
        for c in combinations([t for t in range(9876, 9960, 2) if t != 9942], 2)
    ]
    jobs += list(combinations(range(9876, 9960, 2), 2))
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] == -91 for r in out), out[:2])
    Path("pressreverse-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91 and out[0][1] < 6049:
        _, _, t, c, _ = out[0]
        b = reverse(c)[: 2 * t] + current[2 * 9982 :] + bytes(120)
        j = next(p[0] for p in rows(run(b)) if p[1] == 91)
        Path("pressreverse.txt").write_text(compact(b[: 2 * j]))
