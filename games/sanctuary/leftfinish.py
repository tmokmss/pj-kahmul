import random
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from leftorbit import score
from run import encode, rows, run
from select_run import compact

sources = [encode(Path(f".local/lefttrack{i}").read_text()) for i in (13, 14)]


def finish(c):
    i, t, turns = c
    b = bytearray(sources[i][:20676])
    b[2 * t + 1] = 2
    for start, end, aim in turns:
        for j in range(start, end):
            b[2 * j] = (b[2 * j] & 192) | aim
    return b


def test(c):
    b = finish(c)
    r = next(rows(run(b, False)))
    if r[7]:
        n, hp, life, m = score(r)
        return -int(m >= 400), hp, n, life, m, c


if __name__ == "__main__":
    g = random.Random(14482)
    beam = [(i, t, ()) for i in range(2) for t in range(10210, 10246)]
    with ThreadPoolExecutor(6) as pool:
        for step in range(12):
            cases = set(beam)
            while len(cases) < 320:
                i, t, turns = g.choice(beam)
                a = g.randint(10208, 10330)
                cases.add(
                    (
                        i,
                        t,
                        turns
                        + (
                            (
                                a,
                                min(10338, a + g.randint(3, 32)),
                                g.choice([1, 2, 4, 8, 5, 6, 9, 10, 0]),
                            ),
                        ),
                    )
                )
            out = sorted(filter(None, pool.map(test, sorted(cases))))
            print(step, out[0][:5], Counter(z[4] for z in out), flush=True)
            beam = []
            seen = set()
            for z in out:
                if z[:4] not in seen:
                    seen.add(z[:4])
                    beam.append(z[-1])
                if len(beam) >= 20:
                    break
            if out[0][0] < 0:
                break
    Path(".local/leftfinish").write_text(repr(out))
    Path("leftfinish.txt").write_text(compact(finish(out[0][-1])))
