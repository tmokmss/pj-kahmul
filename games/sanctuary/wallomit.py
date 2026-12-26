from itertools import product

from wallreserve import Path, ThreadPoolExecutor, base, json, keyboard, rows, run

shots = [
    791,
    1475,
    8944,
    8948,
    10841,
    10845,
    11126,
    11130,
    11682,
    11701,
    12697,
    12709,
    12749,
    12820,
    12995,
    12999,
    13007,
    13011,
    13019,
    13029,
    13046,
]


def omit(q):
    t, d = q
    v = bytearray(base)
    if not d:
        v[2 * t] &= 127
        v[2 * t + 1] &= 127
    else:
        if any(v[2 * i + 1] & 3 for i in (t - 1, t)):
            return
        v[2 * t - 1] |= d
        v[2 * t + 1] |= 3 - d
    if keyboard(v) == v:
        return bytes(v)


def test(q):
    v = omit(q)
    if not v:
        return
    a = list(rows(run(v)))
    shots = [
        next((r[:15] for r in a if r[0] >= i and r[11] == 10), None)
        for i in (10839, 12689, 15900, 17708)
    ]
    return [q, shots, a[-1][:17]]


if __name__ == "__main__":
    with ThreadPoolExecutor(4) as pool:
        out = list(filter(None, pool.map(test, product(shots, [0, 1, 2]))))
    print(len(out), [(q, r[1:3]) for q, _, r in out if r[1] == 91])
    Path("wallomit.json").write_text(json.dumps(out) + "\n")
