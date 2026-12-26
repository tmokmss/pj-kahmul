from gazecheck import Path, ThreadPoolExecutor, gaze, json, keyboard, product, rows, run


def alter(q):
    switch, start, mask = q
    v = bytearray(gaze[: 2 * 16691])
    v[2 * 16639 + 1] &= 253
    v[2 * (16639 + 3 * switch) + 1] |= 2
    for j in range(start, 18):
        i = 16636 + 3 * j
        v[2 * i] = 161 + ((mask >> ((j - start) % 4)) & 1)
    assert keyboard(v) == v
    return bytes(v)


def test(q):
    v = alter(q)
    r = next(rows(run(v, False)))
    if not (r[-1].startswith("WaitTicks(1000,") or r[-1].startswith("Running(1000,")):
        return
    a = list(rows(run(v)))
    t = next(
        (p for p in a[16636:] if p[1] == 87 and p[-1].startswith("Running(1000,")), None
    )
    if not t or t[2] >= 4670 or t[11] != 12:
        return
    w = v[: 2 * t[0]] + gaze[2 * 16691 :]
    assert keyboard(w) == w
    b = list(rows(run(w)))
    return [t[2], q, t[:19], b[16942 + t[0] - 16691][:19], b[-1][:17]]


if __name__ == "__main__":
    jobs = list(product([3, 4, 5, 6, 7, 8, 9, 10], range(0, 12, 2), range(16)))
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(t[-1][1] == 91 for t in out), out[:1])
    Path("gazesecond.json").write_text(json.dumps(out) + "\n")
