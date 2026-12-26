from coverexit import (
    Path,
    ThreadPoolExecutor,
    json,
    keyboard,
    new,
    os,
    reset,
    rows,
    run,
)


def flight(q):
    i, t, delay, kind = q
    w = bytearray(reset(new, i, 0))
    for j in range(t, 5472):
        y = 64 if j >= t + delay and j != t + delay + 1 else 0
        w[2 * j : 2 * j + 2] = bytes([2 | y, y])
    if kind:
        w = bytearray(reset(w, t + delay, kind - 1))
        w[2 * (t + delay + kind + 1) : 2 * (t + delay + kind + 2)] = bytes([66, 64])
    assert keyboard(w) == w
    return bytes(w)


def test(i):
    v = reset(new, i, 0)
    a = list(rows(run(v[: 2 * 5444])))
    t = next((p[0] for p in a[5394:] if p[10] & 8), None)
    if not t:
        return []
    out = []
    for delay in range(3):
        for kind in range(3):
            q = i, t, delay, kind
            w = flight(q)
            r = next(rows(run(w[: 2 * (5472 + kind)], False)))
            assert r[2] == 1157
            z = next(rows(run(w, False))) if r[3] >= 634443 and r[7] == 40 else None
            out.append([q, r[:11], z[:11] if z else None])
    return out


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    with ThreadPoolExecutor(5) as pool:
        out = [r for b in pool.map(test, range(5121, 5167)) for r in b]
    print(len(out), sum(r[2] is not None for r in out), max(out, key=lambda r: r[1][3]))
    Path("coverflight.json").write_text(json.dumps(out) + "\n")
