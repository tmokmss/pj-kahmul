import json
import random
import time
from concurrent.futures import ThreadPoolExecutor

from tracking import encode, keys, rows, run, sys, targets


# The first central passage ends before the boss turns down the right wall.
def test(moves):
    z = next(rows(run(keys[: 2 * 11676] + encode(moves), False)))
    if z[7] == 0 or z[16] not in (313, 400, 401):
        return (9, 9999, 0, moves)
    eyes = [h - 899 for kind, x, y, h, state in targets(z) if kind == 342]
    return len(eyes), sum(eyes), -z[7], moves


if __name__ == "__main__":
    count, seconds, seed = map(int, sys.argv[1:])
    rng = random.Random(seed)
    start = time.monotonic()
    best = {}
    with ThreadPoolExecutor(6) as pool:
        for j in range(0, count, 48):
            cases = []
            for i in range(j, min(j + 48, count)):
                weapon = ["l", "lp", "lq"][i % 3]
                moves = [weapon]
                for _ in range(6):
                    moves.append(
                        rng.choice(
                            ["ljf", "lf", "uf", "luf", "ruf", "rjf", "ujf", "jf"]
                        )
                        + "35"
                    )
                cases.append(" ".join(moves))
            for result in pool.map(test, cases):
                name = result[-1].split()[0]
                if name not in best or result < best[name]:
                    best[name] = result
            if time.monotonic() - start > seconds:
                break
    print(
        json.dumps(
            {
                "tests": j + len(cases),
                "seconds": time.monotonic() - start,
                "seed": seed,
                "best": best,
            },
            indent=2,
        )
    )
