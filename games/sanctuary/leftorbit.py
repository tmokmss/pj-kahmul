import re
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from run import encode, rows, run

base = encode(Path("snackfall.txt").read_text())


def place(c):
    k, d = c
    b = bytearray(base)
    for i in range(9265, 9600):
        b[2 * i] = 1 if i < 9265 + k else 2 if 9550 <= i < 9550 + d else 0
    return b


def score(r):
    eyes = [int(x) - 899 for x in re.findall(r"\|342,-?\d+,-?\d+,(\d+),21", r[-1])]
    return len(eyes), sum(max(0, hp) for hp in eyes), -r[7], r[16]


def test(c):
    b = place(c)
    r = next(rows(run(b[:19726], False)))
    if r[16] != 222:
        return
    x = r[17]
    n = 10113 + max(1, (x - 56832) // 938 + 1) + 63 + 121
    e = next(rows(run(b[: 2 * n], False)))
    if e[7]:
        return *score(e), x // 512, n, c


if __name__ == "__main__":
    cases = list(product(range(143, 266), [0, 3, 5, 7, 9]))
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(
        len(cases),
        len(out),
        Counter(z[3] for z in out),
        out[:1],
        [z for z in out if z[4] <= 190][:2],
    )
    Path(".local/leftorbit").write_text(repr(out))
