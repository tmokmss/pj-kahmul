import json
import re
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from headxp import switch
from run import rows, run
from select_run import compact


def aim(c):
    z, t, h, p = c
    b = switch(z)
    for i in range(t, t + h):
        b[2 * i] = (b[2 * i] & 67) | 4 | (128 if i % 2 == p else 0)
    return b


def test(c):
    b = aim(c)
    r = next(rows(run(b[:20630], False)))
    hp = sum(max(int(i) - 899, 0) for i in re.findall(r"\|342,\d+,\d+,(\d+),", r[-1]))
    if hp <= 9:
        a = next(rows(run(b, False)))
        return -a[1], hp, a[2], r[16], c


if __name__ == "__main__":
    a = json.loads(Path(".local/headxp").read_text())
    cases = list(
        product(
            [a[0][-1], a[1][-1]],
            range(10230, 10279),
            [2, 4, 6, 8, 10, 13, 17],
            range(2),
        )
    )
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), Counter(z[1] for z in out), out[:1])
    Path(".local/headeye").write_text(json.dumps(out))
    if out and out[0][0] == -91:
        b = aim(out[0][-1])
        n = next(r[0] for r in rows(run(b)) if r[1] == 91)
        Path("headeye.txt").write_text(compact(b[: 2 * n]))
