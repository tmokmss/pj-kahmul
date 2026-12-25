from detachkingfire import (
    Path,
    ThreadPoolExecutor,
    compact,
    firing,
    json,
    product,
    rows,
    run,
)

b = firing((18, 0, 0))


def change(c):
    start, n, aim = c
    v = b.copy()
    for t in range(start, start + n):
        i = (11606 + t) * 2
        v[i] = v[i] & 115 | aim | (128 if aim and t % 2 == 0 else 0)
        v[i + 1] = v[i + 1] & 127 | (v[i] & 128)
    return v


def test(c):
    r = next(rows(run(change(c), False)))
    return [-r[1], r[2], c]


if __name__ == "__main__":
    cases = [
        c
        for c in product(range(1796, 2040, 4), [4, 10, 20, 40, 70, 100], [0, 4, 8])
        if c[0] + c[1] <= 2040
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    print(len(out), sum(x[0] == -91 for x in out), out[:3])
    Path("detachbat-search.json").write_text(json.dumps(out) + "\n")
    if out[0][0] == -91:
        Path("detachbat.txt").write_text(compact(change(out[0][-1])))
