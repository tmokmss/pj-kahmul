import random
import sys
import time
from concurrent.futures import ThreadPoolExecutor

from combat import foe
from run import Path, encode, rows, run
from select_run import compact

base = encode(Path(".local/aim15").read_text()) + encode("ruf72")


def shoot(c):
    b = bytearray(base)
    for i, j, d in c:
        for t in range(i, i + j):
            b[2 * t] = b[2 * t] & ~12 | d
    r = next(rows(run(b, False)))
    eyes = foe(r, 3)
    return sum(max(0, t[3] - 899) for t in eyes), r[16], len(eyes), c, b


if __name__ == "__main__":
    n, limit, seed = map(int, sys.argv[1:])
    start = time.monotonic()
    g = random.Random(seed)
    beam = [()]
    with ThreadPoolExecutor(6) as pool:
        for j in range(0, n, 100):
            batch = [
                g.choice(beam)
                + ((g.randint(11305, 11388), g.randint(1, 18), g.choice([0, 4, 8])),)
                for _ in range(min(100, n - j))
            ]
            ans = sorted(pool.map(shoot, batch))
            print(j, ans[0][:-1], flush=True)
            beam = [x[-2] for x in ans[:10]]
            for _, m, _, c, b in ans:
                if m in (400, 401):
                    Path(".local/earlyeyes").write_text(compact(b))
                    Path(".local/onepass").write_text(compact(b + encode("uf490")))
                    print("done", c, flush=True)
                    sys.exit()
            if time.monotonic() - start > limit:
                break
