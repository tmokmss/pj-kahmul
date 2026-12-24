from random import Random

from combat import foe
from shiftboss import Path, ThreadPoolExecutor, encode, rows, run

source = encode(Path(".local/westeyes11").read_text())


def build(c):
    start, n, p, q = c
    b = bytearray(source)
    for i in range(start, start + n):
        b[2 * i] ^= 128
    for t, dt, n in ((10679, p, 4), (10743, q, 6)):
        b[2 * t + 1 : 2 * (t + n) : 2] = bytes(n)
        b[2 * (t + dt) + 1] = source[2 * t + 1]
    return b


def test(c):
    b = build(c)
    r = next(rows(run(b, False)))
    if not r[7]:
        return
    eyes = foe(r, 3)
    hp = sum(max(0, z[3] - 899) for z in eyes)
    left = sum(max(0, z[3] - 899) for z in eyes if z[1] < 150)
    return hp + left * 4, hp, left, -r[7], c


if __name__ == "__main__":
    g = Random(414)
    with ThreadPoolExecutor(6) as pool:
        cases = [
            (
                g.randint(10616, 10770),
                g.randint(1, 32),
                g.randint(-6, 7),
                g.randint(-8, 8),
            )
            for _ in range(2000)
        ]
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(out), out[:4])
    Path(".local/westhit").write_text(repr(out))
