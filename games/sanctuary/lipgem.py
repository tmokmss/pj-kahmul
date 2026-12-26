from lipdive import Path, ThreadPoolExecutor, dive, json, keyboard, product, rows, run

bases = [dive((789, 792, 797, i)) for i in (797, 798)]


def gem(q):
    k, t, u = q
    v = bytearray(bases[k])
    for i, j in [(1382, t), (1428, u)]:
        v[2 * i : 2 * i + 6] = bytes([8, 0]) * 3
        v[2 * j : 2 * j + 6] = bytes([8, 2, 8, 0, 136, 129])
    assert keyboard(v) == v
    return bytes(v)


def test(q):
    v = gem(q)
    p = next(rows(run(v[: 2 * 1548], False)))
    if p[13] < 41:
        return
    return [q, p[:15], next(rows(run(v, False)))[:17]]


if __name__ == "__main__":
    jobs = list(product(range(2), range(1376, 1386), range(1410, 1454)))
    with ThreadPoolExecutor(5) as pool:
        out = list(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[2][1] == 91 for r in out), out[:1])
    Path("lipgem.json").write_text(json.dumps(out) + "\n")
