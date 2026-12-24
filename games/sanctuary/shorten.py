import random
import time
from concurrent.futures import ThreadPoolExecutor

from run import Path, encode, rows, run, sys
from select_run import compact


def trial(case):
    i, n = case
    if time.monotonic() > deadline:
        return
    k = prefix[: 2 * i] + prefix[2 * (i + n) :]
    r = next(rows(run(k, False)))
    if (
        r[1] == target[1]
        and r[3:20] == target[3:20]
        and r[21:] == target[21:]
        and r[2] < target[2]
    ):
        return target[2] - r[2], i, n


if __name__ == "__main__":
    count, seconds, seed = map(int, sys.argv[1:])
    deadline = time.monotonic() + seconds
    keys = encode(Path("sanctuary.txt").read_text())
    rng = random.Random(seed)
    with ThreadPoolExecutor(7) as pool:
        for level, start, stop, width in [
            (87, 8648, 9220, 90),
            (88, 8220, 8550, 66),
            (85, 7740, 7960, 64),
            (81, 220, 1480, 90),
            (82, 1650, 2820, 40),
        ]:
            if time.monotonic() > deadline:
                break
            a = list(rows(run(keys)))
            target = next(r for r in a if r[1] == level)
            prefix = keys[: 2 * target[0]]
            cases = [
                (rng.randrange(start, stop), rng.randint(1, width))
                for _ in range(count)
            ]
            res = sorted(filter(None, pool.map(trial, cases)), reverse=True)
            print(level, len(res), res[:4], flush=True)
            for dt, i, n in res[:10]:
                new = keys[: 2 * i] + keys[2 * (i + n) :]
                out = run(new)
                if (
                    "SAVE " in out
                    and int(out.split("SAVE ")[1].splitlines()[0]) < a[-1][2]
                ):
                    keys = new[: next(r[0] for r in rows(out) if r[1] == 91) * 2]
                    Path(".local/short").write_text(compact(keys))
                    print(i, n, out.split("SAVE ")[1].splitlines()[0], flush=True)
                    break
