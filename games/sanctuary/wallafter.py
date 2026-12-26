from itertools import product

from wallshot import Path, ThreadPoolExecutor, json, keyboard, new, rows, run, shot


def after(q):
    switch, delay, start, end, back = q
    v = bytearray(
        shot(((12994, switch), 13027, 136))[: 2 * 13066]
        + bytes(2 * delay)
        + new[2 * 13103 :]
    )
    for i in range(13164, 13235):
        t = i - 37 + delay
        v[2 * t] = v[2 * t] & 252 | 2 * (start <= i < end) | (i >= back)
    assert keyboard(v) == v
    return bytes(v)


def test(q):
    v = after(q)
    r = next(rows(run(v[: 2 * 13319], False)))
    if r[1] != 85 or r[7] < 22 or r[2] >= 3559:
        return
    a = list(rows(run(v[: 2 * 13319])))
    k = next(t[0] for t in a if t[1] == 85)
    w = v[: 2 * k] + new[2 * 13319 :]
    e = next(rows(run(w, False)))
    return [-e[1], e[2], q, k, e[:17]]


if __name__ == "__main__":
    jobs = list(
        product(
            [13021, 13023, 13025],
            [0, 1],
            range(13168, 13173),
            range(13208, 13215),
            range(13224, 13233),
        )
    )
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(t[0] == -91 for t in out), out[:1])
    Path("wallafter.json").write_text(json.dumps(out) + "\n")
