from itertools import product

from keymap import keyboard
from trimlimit import Path, ThreadPoolExecutor, encode, json, rows, run

base = encode(Path("twinhammer.txt").read_text())


def volley(c):
    start, interval, phase, n = c
    b = bytearray(base[: 2 * start])
    for t in range(start, start + n):
        x = base[2 * t] & 3
        switch = [1, 2][(t - start) % 2] if phase else 0
        b += keyboard(bytes([x | 4 | 128 | 32, switch]))
        b += keyboard(encode(". e"))
        if interval > 1:
            b += keyboard(encode("u"))
    return b + base[2 * (start + n * interval) : 2 * 10384]


def test(c):
    b = volley(c)
    r = next(rows(run(b, False)))
    if r[16] != 501 or r[7] != 24:
        return
    a = rows(run(b).split("@ 10340 ", 1)[1])
    q = next(p for p in a if p[16] == 501)
    if q[2] >= 3583:
        return
    z = b[: 2 * q[0]] + base[2 * 10384 :] + bytes(80)
    p = next(rows(run(z, False)))
    return [-p[1], p[2], c, q[:17], p[:17]]


if __name__ == "__main__":
    jobs = [
        c
        for c in product(range(10203, 10227), [1, 2], [0, 1], range(2, 22, 2))
        if c[0] + c[1] * c[3] <= 10230
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] == -91 for r in out), out[:1])
    Path("hammerstart-search.json").write_text(json.dumps(out) + "\n")
