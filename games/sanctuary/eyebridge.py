from pressglidecheck import (
    Path,
    ThreadPoolExecutor,
    json,
    keyboard,
    product,
    record,
    rows,
    run,
)


def bridge(q):
    i, period, k, phase = q
    v = bytearray(record[: 2 * i])
    for j in range(i, 16740):
        x = 161 if (j - i + phase) % period < k else 162
        v.extend([x, 144 | (record[2 * j + 1] & 3), 0, 0, 0, 8])
    v.extend(record[2 * 16740 :])
    assert keyboard(v) == v
    return v


def test(q):
    v = bridge(q)
    off = len(v) // 2 - len(record) // 2
    a = list(rows(run(v[: 2 * (16841 + off)])))
    h = next((p for p in a[16740:] if p[-1].startswith("Running(1000,")), None)
    if not h:
        return [q, None, a[-1][:17]]
    ammo = next(p[14] for p in reversed(a[: h[0] + 1]) if p[11] == 10)
    return [q, h[:17], ammo]


if __name__ == "__main__":
    jobs = [
        (i, p, k, f)
        for i, p in product(range(16696, 16740), range(2, 5))
        for k, f in product(range(1, p), range(p))
    ]
    with ThreadPoolExecutor(4) as pool:
        out = list(pool.map(test, jobs))
    print(len(jobs), min(h[2] for q, h, _ in out if h))
    Path("eyebridge.json").write_text(json.dumps(out) + "\n")
