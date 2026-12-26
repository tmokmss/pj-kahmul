from eyeclimb import Path, ThreadPoolExecutor, json, keyboard, paths, product, rows, run


def hover(q):
    t, left, delay, aim, hold = q
    v = bytearray(paths[t])
    off = 3 * (t - 4650)
    for i in range(left, 16906 + delay):
        j = 2 * (i + off)
        v[j] = (v[j] & 140) | 1
        v[j + 1] &= 191
    for i in range(16906 + delay, 16906 + delay + hold):
        j = 2 * (i + off)
        v[j] = v[j] & 240 | aim
        if aim == 0:
            v[j] &= 127
            v[j + 1] &= 127
    assert keyboard(v) == v
    return v


def test(q):
    v = hover(q)
    o = 3 * (q[0] - 4650)
    p = next(rows(run(v[: 2 * (16926 + o)], False)))
    if p[7] < 16 or not p[9]:
        return
    r = next(rows(run(v[: 2 * (17079 + o)], False)))
    eyes = [x for x in r[-1].split(" |") if x.startswith("342,") and x.endswith(",21")]
    return [r[16] < 400, -r[7], len(eyes), q, p[:17], r[:17], eyes]


if __name__ == "__main__":
    assert hover((4645, 16906, 0, 4, 0)) == paths[4645]
    jobs = list(
        product(
            [4645, 4646, 4647], range(16882, 16896, 2), range(9), [0, 4, 8], [2, 5, 9]
        )
    )
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(not r[0] for r in out), out[:1])
    Path("eyehover.json").write_text(json.dumps(out) + "\n")
