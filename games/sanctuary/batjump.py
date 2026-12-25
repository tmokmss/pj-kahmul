from detachbat import Path, ThreadPoolExecutor, b, compact, json, product, rows, run


def change(c):
    t, j, h, d = c
    v = b.copy()
    for z in range(2020, 2059):
        i = (11606 + z) * 2
        button = 64 if j <= z < h else 0
        fire = (v[i] & 128) if d == 0 or z < 2030 or z > 2051 else 0
        v[i] = button | fire | (2 if z < t else 1 if z < j + 2 else 0)
        v[i + 1] = button | fire
    return v


def test(c):
    v = change(c)
    p = next(rows(run(v[: 2 * (11606 + 2060)], False)))
    if p[7] >= 15 and p[9] > 0:
        q = next(rows(run(v, False)))
        return [-q[1], q[2], p[:10], c]


if __name__ == "__main__":
    assert change((2035, 2041, 2055, 0)) == b
    cases = list(
        product(range(2026, 2041, 2), range(2026, 2044), range(2046, 2059, 3), range(2))
    )
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), out[:3])
    Path("batjump-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91:
        Path("batjump.txt").write_text(compact(change(out[0][-1])))
