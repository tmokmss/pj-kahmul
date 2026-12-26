from itertools import product

from wallreserve import Path, ThreadPoolExecutor, json, keyboard, reserve, rows, run


def back(q):
    omit, start, end = q
    v = bytearray(reserve([15913] if omit else []))
    v[2 * 17812 + 1] &= 253
    v[2 * end + 1] |= 2
    for i in range(17710, 17725):
        b = 128 * (i >= start and (i - start) % 2 == 0)
        v[2 * i] = v[2 * i] & 127 | b
        v[2 * i + 1] = v[2 * i + 1] & 127 | b
    assert keyboard(v) == v
    return bytes(v)


def test(q):
    r = next(rows(run(back(q), False)))
    return [-r[1], r[2], q, r[:17]]


if __name__ == "__main__":
    jobs = list(product([0, 1], range(17710, 17725), range(17761, 17822, 3)))
    with ThreadPoolExecutor(5) as pool:
        out = sorted(pool.map(test, jobs))
    print(len(out), sum(t[0] == -91 for t in out), out[:1])
    Path("wallreturn.json").write_text(json.dumps(out) + "\n")
