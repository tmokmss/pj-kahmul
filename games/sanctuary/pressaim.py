from pressfinecheck import Path, ThreadPoolExecutor, json, product, rows, run, selected
from select_run import compact


def aim(c):
    v = bytearray(selected[:19710])
    for t in c:
        i = t * 2
        v[i] |= 132
        v[i + 1] |= 128
    return v


def test(c):
    v = aim(c)
    r = next(rows(run(v, False)))
    if r[16] != 501 or r[7] != 21:
        return
    a = list(rows(run(v)))
    t = next(r[0] for r in a if r[16] == 501)
    if t >= 9855:
        return
    p = next(rows(run(v[: 2 * t] + selected[19710:], False)))
    return [-p[1], p[2], t, c]


if __name__ == "__main__":
    cases = [
        (i, j, k)
        for i, j, k in product(range(9655, 9684), range(9670, 9685), range(9675, 9687))
        if i + 2 <= j and j + 2 <= k
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), sum(x[0] == -91 for x in out), out[:2])
    Path("pressaim-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91:
        _, _, t, c = out[0]
        Path("pressaim.txt").write_text(compact(aim(c)[: 2 * t] + selected[19710:]))
