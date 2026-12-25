import random
import sys
from ast import literal_eval
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from leftorbit import score
from leftreserve import swap
from run import encode, rows, run
from select_run import compact


def build(c):
    change, turns = c
    b = swap(change)
    for a, k, d in turns:
        for i in range(a, min(a + k, 10338)):
            b[2 * i] = (b[2 * i] & 192) | d
    return b


def test(c):
    r = next(rows(run(build(c) + encode("p"), False)))
    if r[7] >= 6 and r[11] == 10 and r[14] >= limit:
        n, hp, life, m = score(r)
        return -int(m >= 400), hp + n * 3, -r[14], life, r[17] // 512, c


if __name__ == "__main__":
    limit = int(sys.argv[1])
    g = random.Random(706)
    beam = [
        (z[-1], ())
        for z in literal_eval(Path(".local/leftreserve").read_text())
        if z[3] <= -limit
    ][:30]
    with ThreadPoolExecutor(6) as pool:
        for step in range(14):
            cases = set(beam)
            while len(cases) < 280:
                a, b = g.choice(beam)
                cases.add(
                    (
                        a,
                        b
                        + (
                            (
                                g.randint(10148, 10310),
                                g.randint(2, 35),
                                g.choice([1, 2, 4, 8, 5, 6, 9, 10, 0]),
                            ),
                        ),
                    )
                )
            out = sorted(filter(None, pool.map(test, sorted(cases))))
            print(step, len(out), out[0][:-1], flush=True)
            beam = []
            seen = set()
            for z in out:
                if z[:-1] not in seen:
                    seen.add(z[:-1])
                    beam.append(z[-1])
                if len(beam) >= 18:
                    break
            if out[0][0] < 0:
                break
    Path(f".local/leftsave{limit}").write_text(repr(out))
    Path(f"leftsave{limit}.txt").write_text(compact(build(out[0][-1])))
