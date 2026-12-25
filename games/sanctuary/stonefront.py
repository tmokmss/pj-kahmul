import random

from capturn import Path, ThreadPoolExecutor, encode, rows, run

base = encode(Path("kickjoin.txt").read_text())


def start(c):
    i, j, k, l, m, n = c
    b = bytearray(
        base[: 2 * 1726]
        + encode(f"rf{i} rjf{j} r rjf{k} rf{l} rj r rjf{m} rf{n} rj r rjf50 rf30")
    )
    return b


def check(c):
    r = next(rows(run(start(c)[:3780], False)))
    if r[7] >= 45:
        return -r[3] // 512, r[4] // 512, -r[8], -r[7], c


if __name__ == "__main__":
    g = random.Random(6051)
    cases = [
        (
            g.randint(1, 16),
            g.randint(1, 5),
            g.randint(40, 50),
            g.randint(4, 19),
            g.randint(39, 50),
            g.randint(5, 20),
        )
        for _ in range(2700)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(check, cases)))
    print(len(out), sum(x[0] < -460 for x in out), out[:2])
    Path(".local/stonefront").write_text(repr(out))
