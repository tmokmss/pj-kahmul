from landcheck import Path, ThreadPoolExecutor, json, keyboard, product, rows, run
from wallreserve import base


def attack(q):
    weapon, t, n, g = q
    v = bytearray(base)
    if weapon:
        v[2 * t - 1] |= 1
        v[2 * 9241 + 1] |= 2
    for i in range(t, min(t + n * g, 9226), g):
        v[2 * i] |= 128
        v[2 * i + 1] |= 128
    assert keyboard(v) == v
    return bytes(v)


def test(q):
    v = attack(q)
    w = bytearray(v[: 2 * 9424])
    w[-1] |= 1
    assert keyboard(w) == w
    r = next(rows(run(w, False)))
    if r[11] != 10 or r[14] < 28:
        return
    a = list(rows(run(v[: 2 * 9450])))
    death = next((p[2] for p in a[9220:] if " |317,1776," not in p[-1]), None)
    e = next(rows(run(v, False)))
    return [-r[14], q, death, r[:17], e[:17]]


if __name__ == "__main__":
    jobs = list(
        product([0, 1], range(9185, 9225, 2), [2, 4, 6, 8, 10, 14, 21], [2, 3, 4])
    )
    with ThreadPoolExecutor(4) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:1])
    Path("landmesa.json").write_text(json.dumps(out) + "\n")
