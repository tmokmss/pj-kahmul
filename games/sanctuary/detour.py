import random
import time
from concurrent.futures import ThreadPoolExecutor

from adaptive import live, pilot, unpack
from run import Path, encode, os, rows, run, sys

os.environ["HAZARDS"] = "1"
keys = encode(Path("route.txt").read_text())
commands = unpack(keys)
from select_run import compact


def test(z):
    start, n = z

    def choose(r, a):
        if len(a) < 1630:
            return commands[len(a)]
        if start <= len(a) < start + n:
            return "."
        return pilot(r, a[1630:])

    s, r = live("", choose, 3800)
    if r[1] != 82 or r[7] < 30 or r[2] >= 1943:
        return
    k = encode(s) + keys[2 * 3289 :]
    out = run(k)
    if "SAVE " in out:
        return (
            int(out.split("SAVE ")[1].splitlines()[0]),
            start,
            n,
            k[: next(x[0] for x in rows(out) if x[1] == 91) * 2],
        )


if __name__ == "__main__":
    count, seconds, seed = map(int, sys.argv[1:])
    rng = random.Random(seed)
    best = 9731
    t = time.monotonic()
    with ThreadPoolExecutor(5) as pool:
        for i in range(0, count, 20):
            cases = [
                (rng.randint(1631, 2670), rng.randint(1, 12))
                for _ in range(min(20, count - i))
            ]
            if not i:
                cases[0] = (1700, 3)
            for score, j, n, k in filter(None, pool.map(test, cases)):
                if score < best:
                    best = score
                    print(i, score, j, n, flush=True)
                    Path(".local/winner").write_text(compact(k))
            if time.monotonic() - t > seconds:
                break
    print(i + len(cases), time.monotonic() - t)
