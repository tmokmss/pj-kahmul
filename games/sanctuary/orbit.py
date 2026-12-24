import concurrent.futures
import os
import random
import re
import time

from run import Path, encode, rows, run, sys


def score(s):
    r = next(
        rows(
            run(
                prefix + encode(s),
                False,
                seed=int(os.environ.get("GAME_SEED", "12345")),
            )
        )
    )
    eyes = [int(v) for v in re.findall(r"\|342,-?\d+,-?\d+,(\d+),21", r[-1])]
    hp = r[7]
    dmg = 808 - sum(max(0, x - 899) for x in eyes)
    return (
        (dmg + hp * 15 if hp >= 5 else -1),
        s,
        hp,
        r[16],
        round(r[3] / 8192, 1),
        len(eyes),
        dmg,
    )


if __name__ == "__main__":
    n, seconds, seed = map(int, sys.argv[1:])
    rand = random.Random(seed)
    prefix = encode(Path("start-orbit.txt").read_text())
    start = time.monotonic()
    beam = ["uf112"]
    count = 0
    with concurrent.futures.ThreadPoolExecutor(6) as pool:
        while count < n and time.monotonic() - start < seconds:
            cases = set()
            for s in beam:
                for k in ["uf", "luf", "ruf", "lf", "rf"]:
                    cases.add(s + " " + k + "80")
            for _ in range(55):
                s = rand.choice(beam)
                t = rand.randint(6, 76)
                cases.add(
                    s
                    + " "
                    + rand.choice(["luf", "ruf", "lf", "rf", "uf"])
                    + str(t)
                    + " "
                    + rand.choice(["uf", "uf", "lf", "rf", "luf", "ruf"])
                    + str(80 - t)
                )
            result = sorted(pool.map(score, sorted(cases)[: n - count]), reverse=True)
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
            if best[0] < 0:
                break
            Path(".local/orbit").write_text(best[1])
            if best[3] >= 400 or best[-1] == 808:
                break
            beam = []
            seen = set()
            for val, s, hp, act, x, ne, dmg in result:
                if val >= 0 and (round(x), dmg // 25) not in seen:
                    beam.append(s)
                    seen.add((round(x), dmg // 25))
                    if len(beam) >= 5:
                        break
