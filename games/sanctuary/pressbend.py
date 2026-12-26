from itertools import combinations

from pressglidecheck import Path, ThreadPoolExecutor, json, keyboard, record, rows, run


def bend(q):
    v = bytearray(record)
    for i in q:
        v[2 * i] ^= 12
    assert keyboard(v) == v
    return v


def test(q):
    v = bend(q)
    p = next(rows(run(v[: 2 * 13049], False)))
    if p[15] > 6 or p[7] != 22:
        return
    a = list(rows(run(v[: 2 * 13052])))
    h = a[-1]
    return [p[15], q, h[:17]]


if __name__ == "__main__":
    shots = [
        i
        for i in [*range(12807, 12830), *range(12983, 13050)]
        if record[2 * i] & 140 in (132, 136)
    ]
    jobs = [(i,) for i in shots] + list(combinations(shots, 2))
    with ThreadPoolExecutor(4) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    Path("pressbend.json").write_text(json.dumps(out) + "\n")
    print(len(jobs), len(out), out[:1])
