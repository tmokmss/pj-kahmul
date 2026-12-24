import re

from lower import Path, ThreadPoolExecutor, encode, random, rows, run

a = encode(Path("divejoin.txt").read_text())


def shot(c):
    i, j, k, t, weapon = c
    b = bytearray(a[: 2 * i] + encode(f"ljf{j} l{k} luj{t} lf90"))
    if weapon:
        b[2 * i + 1] = weapon
    return b


def test(c):
    b = shot(c)
    r = next(rows(run(b, False)))
    m = re.search("322,672,136,([0-9]+),([0-9]+)", r[-1])
    if m and r[7]:
        return -int(m[2]), int(m[1]), r[3] // 512, r[4] // 512, -r[7], c


if __name__ == "__main__":
    g = random.Random(175)
    for name, start, end in [("before", 5330, 5342), ("after", 5492, 5540)]:
        cases = [
            (
                g.randint(start, end),
                g.randint(1, 9),
                g.randint(1, 4),
                g.randint(4, 24),
                g.randint(0, 2),
            )
            for _ in range(1100)
        ]
        if name == "before":
            cases = [z for z in cases if sum(z[:4]) + 90 <= 5460]
        with ThreadPoolExecutor(6) as pool:
            out = sorted(filter(None, pool.map(test, cases)))
        print(
            name,
            len(cases),
            len(out),
            sum(z[0] == -2 for z in out),
            out[:2],
            flush=True,
        )
        Path(".local/midlane" + name).write_text(repr(out))
