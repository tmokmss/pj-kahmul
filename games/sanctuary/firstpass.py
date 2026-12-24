import random
import sys
import time
from concurrent.futures import ThreadPoolExecutor

from combat import foe
from run import Path, encode, rows, run
from select_run import compact

a = encode(Path("retreat.txt").read_text())


def position(k):
    return (
        a[: 2 * 10156]
        + encode(f"r{k} .{292 - k}")
        + a[2 * 10448 : 2 * 10864]
        + encode("uf222")
    )


def evaluate(b, fine, reserve=0):
    r = next(rows(run(b, False)))
    if not r[7] or r[16] not in (311, 312, 313, 400, 401):
        return
    eyes = foe(r, 3)
    x, y = r[3] // 512, r[4] // 512
    hp = sum(max(0, t[3] - 899) for t in eyes)
    dist = min([abs(x - t[1]) + abs(y - t[2]) for t in eyes], default=0)
    if fine:
        score = (
            hp
            + dist * 0.35
            - min(15, r[7]) * 2
            + (0 if r[11:13] == [12, 1] else 23)
            + max(0, (y - r[18] / 512) - 80) * 0.55
        )
    else:
        score = (
            hp + dist * 0.57 - min(15, r[7]) * 4 + int(r[11] == 12 and r[12] > 1) * 20
        )
    score += max(0, reserve - r[7]) * 19
    return score, hp, len(eyes), x, y, r[7], r[16], b


def search(n, limit, seed, fine):
    if fine:
        beam = [
            encode(Path(".local/eye" + str(i)).read_text())[: 2 * 11206]
            for i in (6, 8, 12, 18)
        ]
        stride, steps, width, output = 11, 23, 16, "aim"
    else:
        beam = [position(k) for k in (39, 51, 87)]
        stride, steps, width, output = 20, 19, 13, "eye"
    advance(n, limit, seed, fine, beam, stride, steps, width, output)


def advance(n, limit, seed, fine, beam, stride, steps, width, output, reserve=0):
    start = time.monotonic()
    g = random.Random(seed)
    with ThreadPoolExecutor(7) as pool:
        count = 0
        for step in range(steps):
            cases = set()
            for b in beam:
                for move in [
                    "luf",
                    "ruf",
                    "uf",
                    "lf",
                    "rf",
                    "ljf",
                    "ujf",
                    "rjf",
                    "df",
                    "jf",
                    "f",
                ]:
                    cases.add(b + encode(move + str(stride)))
                for _ in range(6):
                    t = g.randint(1, stride - 1)
                    cases.add(
                        b
                        + encode(
                            g.choice(
                                [
                                    "uf",
                                    "luf",
                                    "ruf",
                                    "ujf",
                                    "lf",
                                    "ljf",
                                    "rjf",
                                    "ufp",
                                    "ufq",
                                ]
                            )
                            + str(t)
                            + " "
                            + g.choice(["uf", "lf", "rf", "luf", "ruf", "df"])
                            + str(stride - t)
                        )
                    )
            batch = sorted(cases)[: n - count]
            count += len(batch)
            results = sorted(
                filter(None, pool.map(lambda b: evaluate(b, fine, reserve), batch))
            )
            if not results:
                break
            best = results[0]
            print(count, step, best[:-1], flush=True)
            Path(".local/" + output + str(step)).write_text(compact(best[-1]))
            if not best[1] or count >= n or time.monotonic() - start > limit:
                break
            seen = set()
            beam = []
            for _, hp, num, x, y, h, m, b in results:
                key = x // 18, y // 18, h // 6, num
                if key not in seen:
                    seen.add(key)
                    beam.append(b)
                    if len(beam) >= width:
                        break


if __name__ == "__main__":
    search(*map(int, sys.argv[1:]), fine=False)
