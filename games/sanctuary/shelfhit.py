import itertools

from shelffuel import Path, ThreadPoolExecutor, fast, json, keyboard, os, re, rows, run


def change(v, i, offset, hold):
    j = i + offset
    w = bytearray(v[: 2 * j] + v[2 * i : 2 * i + 2] + v[2 * (i + 219) :])
    w[2 * j : 2 * j + 2] = bytes([193, 192])
    for z in range(j + 1, j + 1 + hold):
        w[2 * z] |= 64
        w[2 * z + 1] |= 64
    assert keyboard(w) == w
    return w


def observe(v, s, p):
    start = p[2] + 4 * (p[8] < 9)
    a = list(rows(run(v, seed=s)))[p[0] :]
    gates = [
        next(
            (r[2] - start for r in a if re.search(rf"\|322,{x},\d+,\d+,2\b", r[-1])),
            None,
        )
        for x in (1584, 864, 672)
    ]
    hits = [
        [r[2] - start, q[7] - r[7]]
        for q, r in itertools.pairwise(a)
        if q[7] > r[7] and 460 <= r[2] - start <= 505
    ]
    pos = next((r[3:10] for r in a if r[2] - start == 505), None)
    return gates, hits, pos, a[-1][:8]


def trial(q):
    return q, observe(change(fast[: 9900 * 2], 9455, *q), 12345, ref[8303])


def extend(q):
    h, d = q
    v = change(fast[: 9900 * 2], 9455, 0, h)
    i = 2 * (9695 - 218)
    return q, observe(v[:i] + bytes([1, 0]) * d + v[i:], 12345, ref[8303])


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    ref = list(rows(run(fast)))
    with ThreadPoolExecutor(4) as pool:
        out = list(pool.map(trial, [(i, h) for i in range(-6, 1) for h in range(16)]))
        Path("shelfhit.json").write_text(json.dumps(out) + "\n")
        print(sorted([(r[0][0], q, r[2]) for q, r in out if r[0][0]])[:6])
        extended = list(
            pool.map(extend, [(h, d) for h in range(16) for d in range(1, 17)])
        )
        Path("shelfextend.json").write_text(json.dumps(extended) + "\n")
        print(sorted([(r[0][0], q, r[2]) for q, r in extended if r[0][0]])[:6])
