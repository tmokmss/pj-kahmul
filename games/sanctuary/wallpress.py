from itertools import combinations

from wallcheck import Path, ThreadPoolExecutor, json, keyboard, rows, run, wall


def aim(q):
    d, changes = q
    v = bytearray(wall)
    if d:
        v[2 * 13023 : 2 * 13024] = bytes([128 + d, 128])
    for t in changes:
        v[2 * t] ^= 12
    assert keyboard(v) == v
    return bytes(v)


def test(q):
    v = aim(q)
    r = next(rows(run(v[: 2 * 13102], False)))
    if r[15] > 0 or r[7] < 22:
        return [q, r[:17], None, None]
    a = list(rows(run(v[: 2 * 13345])))
    k = next((p[0] for p in a if p[1] == 85), None)
    end = next(rows(run(v[: 2 * k] + wall[2 * 13320 :], False))) if k else None
    return [q, r[:17], a[-1][:17], end[:17] if end else None]


if __name__ == "__main__":
    shots = [
        i for i in range(12993, 13068) if wall[2 * i] & 128 and not wall[2 * i] & 64
    ]
    jobs = [(d, c) for n in range(3) for c in combinations(shots, n) for d in (0, 4, 8)]
    with ThreadPoolExecutor(4) as pool:
        out = list(pool.map(test, jobs))
    print(
        len(jobs),
        sum(t[2] is not None for t in out),
        sum(bool(t[-1]) for t in out),
        sum(bool(t[-1]) and t[-1][1] == 91 for t in out),
    )
    Path("wallpress.json").write_text(json.dumps(out) + "\n")
