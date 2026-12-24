import json
import random
import sys
import time
from concurrent.futures import ThreadPoolExecutor

from bounds import Path, encode, prefix, rows, run, trial
from select_run import compact

keys = encode(Path("glide.txt").read_text())


def cross(m):
    data = prefix + encode(m)
    trace = rows(run(data))
    for r in trace:
        if r[1] == 80 and r[4] >= 380 * 512:
            if r[7] == 50 and r[3] == 61 * 512 and r[8] >= 13 and r[0] < 403:
                return r[0], m
            break


def finish(case):
    i, m = case
    a = (prefix + encode(m))[: 2 * i] + keys[806:]
    r = next(rows(run(a, False)))
    return r[1], r[2], r[7], i, m


if __name__ == "__main__":
    n, seconds, seed = map(int, sys.argv[1:])
    g = random.Random(seed)
    start = time.monotonic()
    top = {}
    with ThreadPoolExecutor(6) as pool:
        for i in range(0, n, 96):
            batch = []
            for _ in range(min(96, n - i)):
                batch.append(
                    f"l{g.randint(35, 61)} lj{g.randint(3, 20)} l{g.randint(22, 55)} lj{g.randint(2, 20)} l{g.randint(10, 50)} .65"
                )
            for result in pool.map(cross, batch):
                if result:
                    t, m = result
                    top.setdefault(t, m)
            if time.monotonic() - start > seconds:
                break
        results = sorted(pool.map(finish, top.items()), key=lambda r: r[3])
        witnesses = json.loads(Path("bounds.json").read_text())["best"]
        holdout = {
            k: [trial(m, j) for j in range(90211, 90219)]
            for k, (r, m) in witnesses.items()
        }
        wins = [r for r in results if r[0] == 91 and r[1] < 7933]
        if wins:
            _, _, _, iwin, m = wins[0]
            Path(".local/slope-win").write_text(
                compact((prefix + encode(m))[: 2 * iwin] + keys[806:])
            )
        print(i + len(batch), len(results), results[:3], wins[:1])
        Path("slope-search.json").write_text(
            json.dumps(
                {"count": i + len(batch), "results": results, "holdout": holdout},
                indent=2,
            )
            + "\n"
        )
