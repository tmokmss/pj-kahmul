import random

from maxexit import Path, ThreadPoolExecutor, a, encode, rows, run
from maxeye import fire
from select_run import compact

original = a[:13528] + encode("uf72 rf43 f8 l55 f136")
sources = [original[:13966] + a[14054:], fire((10135, 37, 1))]


def change(c):
    m, i, j = c
    b = bytearray(sources[m])
    for x in range(i - 26 * m, i - 26 * m + j):
        b[2 * x] &= 127
    return b


def test(c):
    r = next(rows(run(change(c), False)))
    return -int(r[1] == 91), r[2] if r[1] == 91 else -r[2], -r[7], c


if __name__ == "__main__":
    g = random.Random(719)
    cases = [
        (m, g.randint(6766, 6920), g.randint(1, 110))
        for _ in range(640)
        for m in (0, 1)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    print(out[:4], sum(z[0] < 0 for z in out))
    Path(".local/exitfire").write_text(repr(out))
    if out[0][0] < 0:
        Path(".local/newexit").write_text(compact(change(out[0][-1])))
