from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from leftjoin import join
from run import rows, run
from select_run import compact


def mirror(c):
    d = c[2]
    b = bytearray(join(c))
    for i in range(10732 + d, 11034 + d):
        val = b[2 * i]
        if val & 3 in (1, 2):
            b[2 * i] ^= 3
    return b


def test(c):
    b = mirror(c)
    r = next(rows(run(b, False)))
    if r[1] == 91 or r[2] > 6580:
        return -r[1], r[15], r[2], r[7], c


if __name__ == "__main__":
    cases = list(product(range(10405, 10545, 20), range(93, 131), range(-6, 8, 2)))
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), sum(z[0] == -91 for z in out), out[:1])
    Path(".local/leftmirror").write_text(repr(out))
    if out:
        b = mirror(out[0][-1])
        end = next((r[0] for r in rows(run(b)) if r[1] == 91), len(b) // 2)
        Path("leftmirror.txt").write_text(compact(b[: 2 * end]))
