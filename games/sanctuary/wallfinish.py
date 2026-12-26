from wallreserve import base
from wallwait import Path, ThreadPoolExecutor, json, keyboard, product, rows, run, wait

cases = [base, wait((16046, 8, 3, 128))]


def land(v, n, x, t):
    v = bytearray(v)
    for j in range(19):
        i = 17346 + 6 * j
        v[2 * i : 2 * i + 2] = bytes([132, 128]) if j < n else bytes(2)
    for i in range(17710, 17725):
        k = 2 * i
        y = 128 * (i >= t and (i - t) % 2 == 0)
        v[k] = v[k] & 67 | y
        v[k + 1] = v[k + 1] & 127 | y
        if x and 17718 <= i <= 17724:
            v[k] = v[k] & 252 | (1 if i < x else 2)
    assert keyboard(v) == v
    return bytes(v)


def finish(q):
    b, n, x, t = q
    return land(cases[b], n, x, t)


def test(q):
    v = finish(q)
    r = next(rows(run(v, False)))
    if r[1] == 91:
        return [r[2], q, r[:17]]


if __name__ == "__main__":
    jobs = list(product(range(2), range(19), range(17719, 17726), range(17711, 17719)))
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:1])
    Path("wallfinish.json").write_text(json.dumps(out) + "\n")
