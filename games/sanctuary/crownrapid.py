from hammerstart import (
    Path,
    ThreadPoolExecutor,
    encode,
    json,
    keyboard,
    product,
    rows,
    run,
)

base = encode(Path("hammerdrum.txt").read_text())


def rapid(c):
    t, n, mask = c
    b = bytearray(base[: 2 * t])
    for i in range(t, t + n):
        if mask & (1 << (i % 4)):
            b += keyboard(bytes([base[2 * i] | 160, base[2 * i + 1]])) + keyboard(
                encode(". e")
            )
        else:
            b += base[2 * i : 2 * i + 2]
    return b + base[2 * (t + n) : 2 * 13367]


def test(c):
    b = rapid(c)
    r = next(rows(run(b, False)))
    if r[7] != 21 or "900," not in r[-1]:
        return
    q = next(
        (p for p in rows(run(b).split("@ 13260 ", 1)[1]) if "WaitTicks(900," in p[-1]),
        None,
    )
    if not q or q[2] >= 4278:
        return
    return [q[2], c, q[:15]]


if __name__ == "__main__":
    jobs = [
        (t, n, m)
        for t, n, m in product(range(13265, 13364, 4), range(4, 76, 4), range(1, 16))
        if t + n <= 13367
    ]
    with ThreadPoolExecutor(7) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:3])
    Path("crownrapid-search.json").write_text(json.dumps(out) + "\n")
