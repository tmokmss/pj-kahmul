from walllate import (
    Path,
    ThreadPoolExecutor,
    combinations,
    json,
    late,
    rows,
    run,
    times,
)
from wallreserve import base, keyboard


def stock(q):
    v = late(q)
    if v is None:
        return
    w = bytearray(v[: 2 * 13066] + base[2 * 13066 :])
    w[2 * 13027] = 136
    assert keyboard(w) == w
    return bytes(w)


def test(q):
    v = stock(q)
    if v is None:
        return
    r = next(rows(run(v[: 2 * 13066], False)))
    if r[7] < 22 or r[15] > 6:
        return
    a = list(rows(run(v[: 2 * 13067])))
    ammo = next(t[14] for t in reversed(a) if t[11] == 10)
    e = next(rows(run(v, False)))[:17] if r[16] == 501 else None
    return [r[15], -ammo, q, r[:17], e]


if __name__ == "__main__":
    jobs = list(combinations(times, 2))
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(bool(t[-1]) for t in out), out[:1])
    Path("wallstock.json").write_text(json.dumps(out) + "\n")
