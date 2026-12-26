from lipverify import (
    Path,
    ThreadPoolExecutor,
    json,
    keyboard,
    product,
    record,
    rows,
    run,
)


def release(i):
    v = bytearray(record)
    v[2 * i - 2] |= 32
    v[2 * i - 1] |= 16
    v[2 * i : 2 * i + 2] = bytes([128, 128])
    if keyboard(v) != v:
        return [i, None]
    a = list(rows(run(v)))
    return [i, a[i + 2][:15] if len(a) > i + 2 else None, a[-1][:17]]


def pause(q):
    x, y = q
    w = record[:1558] + bytes(2 * x) + record[1558:1598] + bytes(2 * y) + record[1598:]
    assert keyboard(w) == w
    return [q, next(rows(run(w, False)))[:17]]


def simplify(mask):
    v = bytearray(record)
    if mask & 1:
        for i in range(14310, 14313):
            v[2 * i + 1] &= 252
    if mask & 2:
        for i in range(1435, 1467):
            v[2 * i] &= 252
    assert keyboard(v) == v
    a = list(rows(run(v)))
    return [
        mask,
        [a[i][:15] for i in (1456, 14311, 14312, 14313, 14395, 15890)],
        a[-1][:17],
    ]


if __name__ == "__main__":
    v = record
    points = [
        i
        for i in range(2, len(v) // 2 - 1)
        if v[2 * i - 2] & 64
        and not v[2 * i] & 64
        and v[2 * i + 2] & 64
        and not v[2 * i - 2] & 32
    ]
    with ThreadPoolExecutor(4) as pool:
        tests = list(pool.map(release, points))
        delays = list(pool.map(pause, product([0, 1, 2, 3, 5, 10, 20, 50], repeat=2)))
        controls = list(pool.map(simplify, range(4)))
    Path("liprelease.json").write_text(
        json.dumps({"tests": tests, "delays": delays, "controls": controls}) + "\n"
    )
    print(
        [(r[0], r[-1][2]) for r in tests if r[-1] and r[-1][1] == 91],
        sum(p[1:3] == [91, 5764] for q, p in delays),
        [p[1:3] for _, _, p in controls],
    )
