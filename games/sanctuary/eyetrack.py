import random
import re

from eyepixel import Path, ThreadPoolExecutor, shift
from run import rows, run


def aim(c):
    b = shift((141, 9491, 1, 9948))
    for t, k, d in c:
        for i in range(t, t + k):
            b[2 * i] = (b[2 * i] & ~12) | d
    return b


def test(c):
    r = next(rows(run(aim(c)[:20962], False)))
    hp = [int(x) - 899 for x in re.findall(r"\|342,-?\d+,-?\d+,(\d+),21", r[-1])]
    return -int(r[16] in (400, 401)), sum(hp), len(hp), -r[7], r[3], r[4], c


if __name__ == "__main__":
    g = random.Random(419)
    out = [test(())]
    with ThreadPoolExecutor(6) as pool:
        for gen in range(8):
            cases = {
                g.choice(out)[-1]
                + ((g.randint(10398, 10474), g.randint(1, 23), g.choice((0, 4, 8))),)
                for _ in range(320)
            }
            out = sorted(
                {x[:-1]: x for x in [*pool.map(test, sorted(cases)), *out]}.values()
            )[:16]
            print(gen, out[0], flush=True)
            if out[0][0] < 0:
                break
    Path(".local/eyetrack").write_text(repr(out))
