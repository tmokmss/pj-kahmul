import concurrent.futures
import os
import random
import time

from run import Path, encode, rows, run, sys


def test(case):
    start, n = case
    if time.monotonic() - t > seconds:
        return
    keys = prefix[: 2 * start] + prefix[2 * (start + n) :]
    r = next(rows(run(keys, False, seed=int(os.environ.get("GAME_SEED", "12345")))))
    if (
        r[1] == stage
        and r[3:20] == target[3:20]
        and r[21:] == target[21:]
        and r[2] < target[2]
    ):
        return (target[2] - r[2], start, n)


if __name__ == "__main__":
    limit, seconds, seed = map(int, sys.argv[1:])
    t = time.monotonic()
    a = list(
        rows(
            run(
                encode(Path("second.txt").read_text()),
                seed=int(os.environ.get("GAME_SEED", "12345")),
            )
        )
    )
    rand = random.Random(seed)
    with concurrent.futures.ThreadPoolExecutor(5) as pool:
        for stage, x, y, maxn in [
            (87, 8179, 9170, 70),
            (82, 1598, 2750, 45),
            (85, 7310, 7866, 40),
        ]:
            target = next(r for r in a if r[1] == stage)
            prefix = encode(Path("second.txt").read_text())[: 2 * target[0]]
            cases = [(rand.randint(x, y), rand.randint(1, maxn)) for _ in range(limit)]
            results = sorted(filter(None, pool.map(test, cases)), reverse=True)
            print(
                stage,
                len(results),
                results[:4],
                round(time.monotonic() - t, 2),
                flush=True,
            )
