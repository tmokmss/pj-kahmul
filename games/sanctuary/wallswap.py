from itertools import combinations

from wallpress import Path, ThreadPoolExecutor, json, keyboard, rows, run, wall

times = [
    i
    for i in range(12689, 12839)
    if not (
        12698 <= i <= 12746
        and wall[2 * i : 2 * i + 2] in (bytes(2), bytes([0, 8]))
        or 12753 <= i <= 12815
    )
]


def invert(keys, times, q, missile):
    i, j = q
    v = bytearray(keys)
    for t in times:
        k = 2 * t + 1
        step = v[k] & 3
        if t in q:
            step = 0 if step else (2 if missile else 1)
        elif i < t < j and step:
            step = 3 - step
        v[k] = v[k] & 252 | step
        if step:
            missile = step == 1
    if keyboard(v) != v:
        return
    return bytes(v)


def swap(q):
    return invert(wall, times, q, False)


def test(q):
    v = swap(q)
    if v is None:
        return
    r = next(rows(run(v[: 2 * 13102], False)))
    if r[7] < 22 or r[15] > 2:
        return
    a = list(rows(run(v[: 2 * 13345])))
    p = next((x[:17] for x in a[12991:] if x[16] == 501), None)
    e = next((x[:17] for x in a[13100:] if x[1] == 85), None)
    end = next(rows(run(v[: 2 * e[0]] + wall[2 * 13320 :], False)))[:17] if e else None
    return [q, r[:17], p, e, end]


if __name__ == "__main__":
    jobs = list(combinations(times, 2))
    with ThreadPoolExecutor(5) as pool:
        out = list(filter(None, pool.map(test, jobs)))
    print(
        len(jobs),
        len(out),
        sum(t[1][15] == 0 for t in out),
        sum(bool(t[-1]) and t[-1][1] == 91 for t in out),
    )
    Path("wallswap.json").write_text(json.dumps(out) + "\n")
