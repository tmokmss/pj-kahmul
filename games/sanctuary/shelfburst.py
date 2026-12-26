from itertools import product

from shelffuel import Path, ThreadPoolExecutor, fast, json, keyboard, os, re, rows, run


def burst(q):
    start, jump, n, f, g = q
    v = bytearray(fast)
    for i in range(11096, 11130):
        shot = start <= i < start + 2 * n and (i - start) % 2 == 0 or i in (f, f + g)
        b = 128 * shot + 64 * (i != jump - 1)
        v[2 * i : 2 * i + 2] = bytes(
            [1 + b, b + 2 * (i == start - 1) + (i == start + 2 * n - 1)]
        )
    if start == 11096:
        v[2 * 11095 + 1] |= 2
    assert keyboard(v) == v
    return v


def test(q):
    v = burst(q)[: 2 * 11162]
    r = next(rows(run(v, False)))
    if not re.search(r"\|322,672,200,\d+,2\b", r[-1]):
        return
    a = list(rows(run(v)))
    p = next(p for p in a[11130:] if re.search(r"\|322,672,200,\d+,2\b", p[-1]))
    return [p[2], q, p[:15], a[11113][:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = [
        q
        for q in product(
            range(11096, 11103),
            range(11102, 11109),
            range(3, 7),
            range(11110, 11119),
            [4, 5],
        )
        if q[0] + 2 * q[2] <= q[3]
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:2])
    Path("shelfburst.json").write_text(json.dumps(out) + "\n")
