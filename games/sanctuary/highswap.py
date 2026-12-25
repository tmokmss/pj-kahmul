import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from highjoin import join
from run import rows, run
from select_run import compact


def swap(c):
    j, t, h = c
    b = join((43, 48, 32, j, 0))
    d = 3569 - j
    for i in range(6170, 6245):
        b[2 * (i - d) + 1] = 1 if i == t else 2 if i == h else 0
    return b


def test(c):
    r = next(rows(run(swap(c), False)))
    return -r[1], r[2], r[3] // 512, c


if __name__ == "__main__":
    cases = list(product(range(3546, 3550), range(6170, 6205), range(6223, 6241)))
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    print(Counter(z[0] for z in out), out[:3])
    Path(".local/highswap").write_text(json.dumps(out))
    if out[0][0] == -91:
        Path("highswap.txt").write_text(compact(swap(out[0][-1])))
