import random
import re
import time
from concurrent.futures import ThreadPoolExecutor

from adaptive import pack, unpack
from run import Path, encode, rows, run, sys


def foe(r, stage):
    return [
        tuple(map(int, m))
        for m in re.findall(r"\|(340|342),(-?\d+),(-?\d+),(\d+),(\d+)", r[-1])
        if (m[0] == "340" and stage != 3) or (m[0] == "342" and m[4] == "21")
    ]


def measure(s, stage, prefix, hp_cap, hp_weight):
    r = next(rows(run(prefix + encode(s), False)))
    x, y = r[3] / 512, r[4] / 512
    targets = foe(r, stage)
    if stage == 1:
        hp = sum(t[3] for t in targets)
        if "900," in r[-1] and ",0,100" in r[-1]:
            hp = 0
    elif stage == 3:
        hp = sum(max(0, t[3] - 899) for t in targets)
    else:
        hp = r[15] if r[16] not in (221, 222, 223) else 0
    dist = min((abs(x - t[1]) + abs(y - t[2]) for t in targets), default=0)
    score = (
        -hp
        + min(r[7], 15) * (120 if stage == 1 else 14)
        + min(100, r[9]) * 0.09
        - min(dist, 110) * 0.24
        if r[7]
        else -5000
    )
    if stage == 3 and r[7]:
        score = (
            -hp
            + min(r[7], hp_cap) * hp_weight
            + (36 if r[11:13] == [12, 1] else 0)
            + min(100, r[9]) * 0.09
            - min(dist, 260) * 0.44
        )
    return score, s, r[7], hp, round(x), round(y), r[16], r[11], r[9], targets[:1]


def search(stage, prefix, n, seconds, seed, hp_cap, hp_weight):
    rng = random.Random(seed)
    inputs = pack(unpack(prefix))
    start = time.monotonic()
    result = inputs
    beam = [""]
    count = 0
    with ThreadPoolExecutor(7) as pool:
        while count < n and time.monotonic() - start < seconds:
            cases = set()
            for s in beam:
                for k in ["lf", "rf", "uf", "f", "luf", "ruf"]:
                    cases.add(s + " " + k + "32")
                for _ in range(7):
                    t = rng.randint(1, 25)
                    cases.add(
                        s
                        + " "
                        + rng.choice(
                            ["ljf", "rjf", "jf", "uf", "lf", "rf", "pf", "qf", "df"]
                        )
                        + str(t)
                        + " "
                        + rng.choice(["uf", "rf", "lf", "f"])
                        + str(32 - t)
                    )
            res = sorted(
                pool.map(
                    lambda s: measure(s, stage, prefix, hp_cap, hp_weight),
                    sorted(cases)[: n - count],
                ),
                reverse=True,
            )
            count += len(res)
            best = res[0]
            print(
                count,
                round(time.monotonic() - start, 1),
                best[2:],
                best[1].split()[-2:],
                flush=True,
            )
            if not best[2]:
                break
            result = inputs + best[1]
            if best[3] <= 0:
                break
            beam = []
            seen = set()
            for _, s, hp, enemy, x, y, act, w, inv, target in res:
                key = (x // 12, y // 15, enemy // 36, w)
                if hp and key not in seen:
                    beam.append(s)
                    seen.add(key)
                    if len(beam) >= (8 if stage == 3 else 5):
                        break
    return result


if __name__ == "__main__":
    stage, n, seconds, seed = map(int, sys.argv[1:])
    start_update = {1: 10488, 2: 11530, 3: 11935, 4: 13914}[stage]
    prefix = encode(Path("sanctuary.txt").read_text())[: 2 * start_update]
    Path(".local/fight" + str(stage)).write_text(
        search(stage, prefix, n, seconds, seed, 10, 8)
    )
