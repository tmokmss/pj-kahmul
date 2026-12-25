import random
from concurrent.futures import ThreadPoolExecutor

from run import Path, encode, rows, run

base = encode(Path("rocklink.txt").read_text())


def move(c):
    i, j, k = c
    return base[: 2 * i] + encode(f"uj{j} r{k} rjf45 rf30")


def test(c):
    b = move(c)
    r = next(rows(run(b[: 2 * 512], False)))
    if r[7] and r[3] >= 181 * 512 and r[4] < 350 * 512:
        return r[2], -r[7], r[3] // 512, r[4] // 512, c


if __name__ == "__main__":
    g = random.Random(221)
    cases = [
        (g.randint(423, 449), g.randint(16, 30), g.randint(1, 9)) for _ in range(1000)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(out), out[:2])
    Path(".local/risegap").write_text(repr(out))
