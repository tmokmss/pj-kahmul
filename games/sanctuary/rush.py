import random
import re
import time
from concurrent.futures import ThreadPoolExecutor

from run import Path, encode, rows, run, sys
from select_run import compact

k = encode(Path("lower.txt").read_text())
prefix = bytearray(k[: 2 * 10220])
prefix[2 * 7493 + 1] |= 1
prefix[2 * 7495 + 1] |= 2


def test(b):
    r = next(rows(run(b, False)))
    x, y = r[3] // 512, r[4] // 512
    f = re.search(r"\|340,(\d+),(\d+),(\d+),(\d+)", r[-1])
    if not r[7] or not f:
        return 5000, (), b
    tx, ty, h, m = map(int, f.groups())
    if m >= 1000 or "WaitTicks(900," in r[-1]:
        h = 0
    score = h + 0.4 * (abs(x - tx) + abs(y - ty)) + max(0, 18 - r[7]) * 8
    return score, (h, x, y, r[7], tx, ty, m), b


if __name__ == "__main__":
    n, t, seed = map(int, sys.argv[1:])
    start = time.monotonic()
    g = random.Random(seed)
    beam = [bytes(prefix)]
    count = 0
    with ThreadPoolExecutor(7) as pool:
        for z in range(26):
            cases = []
            for q in beam:
                for move in ["lf", "rf", "uf", "ljf", "rjf", "luf", "ruf", "f"]:
                    cases.append(q + encode(move + "16"))
                for _ in range(6):
                    j = g.randint(1, 15)
                    cases.append(
                        q
                        + encode(
                            g.choice(["lf", "rf", "ljf", "rjf", "ujf", "uf"])
                            + str(j)
                            + " "
                            + g.choice(["rf", "lf", "uf", "f"])
                            + str(16 - j)
                        )
                    )
            cases = cases[: n - count]
            count += len(cases)
            result = sorted(pool.map(test, cases))
            print(count, 10220 + 16 * (z + 1), result[0][:2], flush=True)
            seen = set()
            beam = []
            for _, v, b in result:
                if not v:
                    continue
                h, x, y, hp, tx, ty, m = v
                if h == 0:
                    Path(
                        ".local/rush" + str(len(b) // 2) + "-" + str(x) + "-" + str(hp)
                    ).write_text(compact(b))
                    continue
                key = x // 14, y // 16, h // 60, m
                if key not in seen:
                    beam.append(b)
                    seen.add(key)
                if len(beam) == 9:
                    break
            if (
                count >= n
                or not beam
                or time.monotonic() - start > t
                or result[0][1][0] == 0
                and z >= 18
            ):
                break
