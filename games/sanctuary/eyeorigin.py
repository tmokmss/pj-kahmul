import re
from collections import Counter
from concurrent.futures import ThreadPoolExecutor

from run import Path, encode, rows, run

new = encode(Path("eyestock.txt").read_text())
old = encode(Path("orbitbest.txt").read_text())


def build(k):
    b = bytearray(new[:19896] + old[20056:])
    for i in range(9350, 9695):
        b[2 * i] = (b[2 * i] & ~3) | int(i < 9350 + k)
    return b


def score(b):
    r = next(rows(run(b[:20980], False)))
    eyes = [int(x) - 899 for x in re.findall(r"\|342,-?\d+,-?\d+,(\d+),21", r[-1])]
    return -int(r[16] in (400, 401)), len(eyes), sum(eyes), -r[7], r[16]


def test(k):
    b = build(k)
    a = next(rows(run(b[:19896], False)))
    if a[16] == 222:
        return *score(b), a[17] // 512, k


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, range(70, 263))))
    print(len(out), Counter(x[4] for x in out), out[:4], test(95))
    Path(".local/eyeorigin").write_text(repr(out))
