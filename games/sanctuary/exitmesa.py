from itertools import product

from coverexit import (
    Path,
    ThreadPoolExecutor,
    json,
    keyboard,
    new,
    os,
    reset,
    rows,
    run,
)


def dive(q):
    i, n, d = q
    v = bytearray(new[: 2 * 11105])
    for t in range(i, i + n):
        y = d | 64
        v[2 * t : 2 * t + 2] = bytes([y, 64])
    assert keyboard(v) == v
    return bytes(v)


def test(q):
    w = dive(q)
    a = list(rows(run(w)))
    p = next((p for p in a[q[0] + 1 :] if p[10] & 8 and p[4] >= 218 * 512), None)
    if not p:
        return
    i = p[0]
    v = w[: 2 * i] + new[2 * 11105 :]
    if w[2 * i - 2] & 64:
        v = reset(v, i - 1, 0)
    r = next(rows(run(v[: len(v) - 2 * (18028 - 11124)], False)))
    return [-r[12], -r[13], r[2], q, p[:15], r[:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = [
        q
        for q in product(range(11091, 11105), range(1, 15), [8, 9, 10, 1])
        if sum(q[:2]) <= 11105
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] == -3 for r in out), out[:1])
    Path("exitmesa.json").write_text(json.dumps(out) + "\n")
