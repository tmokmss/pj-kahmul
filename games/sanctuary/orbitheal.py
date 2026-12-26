from collections import Counter

from orbitadapt import (
    Path,
    ThreadPoolExecutor,
    encode,
    json,
    keyboard,
    os,
    prefix,
    rows,
    run,
    trial,
    v,
)


def early(b, hp):
    i = next(
        t
        for threshold, t in [(10, 7530), (22, 7730), (27, 7880), (39, 8040), (50, 8388)]
        if hp <= threshold
    )
    i -= 6597
    a = 8388 - 6597
    e = 8605 - 6597
    z = bytearray(b[: 2 * (i + 1)])
    z[-2] |= 32
    z[-1] |= 16
    z += b[2 * (a + 1) : 2 * e] + b[2 * (i + 1) : 2 * (a + 1)] + b[2 * e :]
    if i != a:
        z[2 * (e - 1)] &= 223
        z[2 * (e - 1) + 1] &= 239
    return bytes(z)


def check(s):
    result = trial((s, 12))
    if len(result) < 5:
        return result
    _, _, _, r, _, _, k = result
    b = encode(prefix) + encode(k)
    z = bytearray(v[2 * 6597 :])
    if r[11] != 1:
        z[2 * 40 + 1] |= 2 if r[11] == 12 else 1
    w = b + early(z, r[7])
    assert keyboard(w) == w
    t = list(rows(run(w, seed=s)))
    heal = next(
        (p[2] - r[2] for p in t if p[1] == 82 and p[7] == 50 and p[2] > r[2]), None
    )
    return result + [heal, t[-1][:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    with ThreadPoolExecutor(4) as pool:
        data = list(pool.map(check, range(273001, 273033)))
    ok = [x for x in data if len(x) > 4]
    print(len(ok), Counter((x[5][1], x[-1][1]) for x in ok), Counter(x[-2] for x in ok))
    Path("orbitheal.json").write_text(json.dumps(data) + "\n")
