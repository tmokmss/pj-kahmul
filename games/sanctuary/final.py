import concurrent.futures
import os
import random
import time

from run import Path, encode, rows, run, sys


def test(s):
    a = next(
        rows(
            run(
                prefix + encode(s),
                False,
                seed=int(os.environ.get("GAME_SEED", "12345")),
            )
        )
    )
    return (
        a[15] - a[7] * 7 if a[7] else 5000,
        s,
        a[7],
        a[16],
        round(a[3] / 8192, 2),
        round(a[4] / 8192, 2),
        a[9],
        a[11:13],
    )


if __name__ == "__main__":
    n, seconds, seed = map(int, sys.argv[1:])
    rand = random.Random(seed)
    prefix = encode(Path("final-start.txt").read_text())
    start = time.monotonic()
    beam = [""]
    count = 0
    with concurrent.futures.ThreadPoolExecutor(7) as pool:
        while count < n and time.monotonic() - start < seconds:
            cases = set()
            for s in beam:
                for k in ["uf", "f", "lf", "rf", "ujf", "df"]:
                    cases.add(s + " " + k + "64")
            for _ in range(34):
                s = rand.choice(beam)
                t = rand.randint(1, 62)
                d = rand.choice(
                    [
                        "uf",
                        "lf",
                        "rf",
                        "f",
                        "luf",
                        "ruf",
                        "ujf",
                        "jf",
                        "rjf",
                        "ljf",
                        "df",
                    ]
                )
                k = rand.choice(
                    ["uf", "uf", "f", "lf", "rf", "uf", "ujf", "rjf", "ljf", "jf"]
                )
                cases.add(
                    s
                    + " "
                    + rand.choice(["p ", "q ", "", "", "", "", "", "", "", ""])
                    + d
                    + str(t)
                    + " "
                    + k
                    + str(64 - t)
                )
            result = sorted(pool.map(test, sorted(cases)[: n - count]))
            count += len(result)
            best = result[0]
            print(
                count,
                round(time.monotonic() - start, 2),
                best[0],
                best[2:],
                best[1].split()[-2:],
                flush=True,
            )
            if best[0] >= 5000:
                break
            Path(".local/end").write_text(best[1])
            if best[3] >= 1000:
                break
            beam = []
            seen = set()
            for val, s, hp, act, x, y, inv, w in result:
                if val < 5000 and (int(x), int(y), w[0]) not in seen:
                    beam.append(s)
                    seen.add((int(x), int(y), w[0]))
                    if len(beam) >= 4:
                        break
