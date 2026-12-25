import random

from eyeammo import Path, ThreadPoolExecutor, encode, rows, run

base = encode(Path("eyesalvo.txt").read_text())


def attack(c):
    t, n, p, q, up = c
    b = bytearray(base)
    for i in range(t, t + n, 2):
        b[2 * i] |= 128
        if i >= up:
            b[2 * i] |= 4
    b[9983 * 2 + 1] = b[10028 * 2 + 1] = 0
    b[2 * p + 1] = 1
    b[2 * q + 1] = 2
    return b


def trial(c):
    b = attack(c)
    r = next(rows(run(b[:20110], False)))
    if r[16] == 222:
        return r[17] // 512, r[3] // 512, -r[7], c


if __name__ == "__main__":
    g = random.Random(8442)
    cases = [
        (
            g.randint(9928, 9944),
            g.randint(12, 36),
            g.randint(9970, 9998),
            g.randint(10008, 10040),
            g.randint(9928, 9970),
        )
        for _ in range(1750)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(trial, cases)))
    print(len(out), sum(x[0] == 372 for x in out), out[:2])
    Path(".local/openeye").write_text(repr(out))
