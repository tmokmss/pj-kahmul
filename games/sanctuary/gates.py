import random
import re
import time
from concurrent.futures import ThreadPoolExecutor

from run import Path, encode, os, rows, run, sys
from select_run import compact

os.environ["HAZARDS"] = "1"
prefix = encode(Path("fastest.txt").read_text())[: 2 * 6650]


def trial(s):
    r = next(rows(run(prefix + encode(s), False)))
    h = int(re.search(r"\|322,336,184,(\d+)", r[-1])[1])
    return (1000 - h, r[7], r[3] // 512, r[4] // 512, s)


def reproduce():
    original = encode(Path("fastest.txt").read_text())
    attack = prefix + encode("lq lf12 ljf23 l ljf17 lf10 " + "ljf2 lf6 " * 13 + "lf18")
    retreat = attack[: 2 * 6786] + encode("rp rjf24 r rjf19 lf4 uf165")
    result = retreat[: 2 * 6845] + encode("f33 uf102") + original[2 * 7138 :]
    assert result == encode(Path("dual.txt").read_text())
    for keys in (original, result):
        trace = list(rows(run(keys)))
        for x in (368, 336):
            active = [
                r[2] for r in trace if re.search(rf"\|322,{x},184,\d+,2\b", r[-1])
            ]
            print(x, active[0], active[-1])
        print(trace[-1][:3])


if __name__ == "__main__":
    count, seconds, seed = map(int, sys.argv[1:])
    rng = random.Random(seed)
    start = time.monotonic()
    top = None
    with ThreadPoolExecutor(6) as pool:
        for j in range(0, count, 50):
            batch = []
            for _ in range(min(50, count - j)):
                a, b, c, d = (
                    rng.randint(4, 17),
                    rng.randint(5, 28),
                    rng.randint(4, 27),
                    rng.randint(2, 14),
                )
                pattern = rng.choice(
                    [
                        "ljf2 lf4",
                        "ljf2 lf6",
                        "ljf4 lf6",
                        "ljf2 lf2",
                        "ljf4 lf4",
                        "lf4 ljf2 l",
                        "lf5 ljf4 l",
                    ]
                )
                repeats = 107 // (len(encode(pattern)) // 2)
                batch.append(
                    f"lq lf{a} ljf{b} l ljf{c} lf{d} "
                    + (pattern + " ") * repeats
                    + "lf18"
                )
            best = max(pool.map(trial, batch))
            if not top or best > top:
                top = best
                print(j, best, flush=True)
                Path(".local/gate").write_text(compact(prefix + encode(top[-1])))
            if time.monotonic() - start > seconds or top[0] >= 32:
                break
    print(j + len(batch), round(time.monotonic() - start, 1))
