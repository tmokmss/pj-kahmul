from batcheck import Path, ThreadPoolExecutor, best, json, keyboard, product, rows, run
from select_run import compact


def rise(c):
    start, h, n = c
    v = bytearray(best[:19714])
    for j in range(9687, 9857):
        mask = 64 if start <= j < start + h or start + h < j <= start + h + n else 0
        for i in (2 * j, 2 * j + 1):
            v[i] = v[i] & 191 | mask
    assert keyboard(v) == v
    return v


def test(c):
    v = rise(c)
    r = next(rows(run(v, False)))
    if r[16] != 501 or r[7] != 21:
        return
    a = list(rows(run(v)))
    t = next(r[0] for r in a if r[16] == 501)
    if t >= 9857:
        return
    p = next(rows(run(v[: 2 * t] + best[19714:], False)))
    return [-p[1], p[2], t, c]


if __name__ == "__main__":
    assert rise((9753, 5, 45)) == best[:19714]
    cases = list(
        product(
            range(9687, 9771, 2), [1, 3, 5, 9, 15, 23, 30], [27, 34, 40, 45, 49, 52]
        )
    )
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(
        len(cases),
        len(out),
        sum(x[0] == -91 for x in out),
        out[:2],
        sorted(out, key=lambda x: x[2])[:2],
    )
    Path("pressrise-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91:
        _, _, t, c = out[0]
        Path("pressrise.txt").write_text(compact(rise(c)[: 2 * t] + best[19714:]))
