import random
import sys
import time
from concurrent.futures import ThreadPoolExecutor

from run import Path, encode, rows, run
from select_run import compact


def test(s):
    r = next(rows(run(s, False)))
    x, y, hp, h, m = r[3] // 512, r[4] // 512, r[7], r[15], r[16]
    if not hp:
        return 5000, (), s
    return (
        h + abs(x - 305) * 0.35 + abs(y - 154) * 0.58 - min(hp, 12) * 1.2,
        (h, x, y, hp, m, r[9]),
        s,
    )


def search(prefix, n, t, seed):
    g = random.Random(seed)
    start = time.monotonic()
    count = 0
    beam = [prefix]
    with ThreadPoolExecutor(7) as pool:
        while count < n and time.monotonic() - start < t:
            options = []
            for b in beam:
                for move in ["uf", "luf", "ruf", "ujf", "ljf", "rjf", "df", "jf"]:
                    options.append(b + encode(move + "24"))
                for _ in range(6):
                    j = g.randint(1, 23)
                    options.append(
                        b
                        + encode(
                            g.choice(
                                [
                                    "ljf",
                                    "rjf",
                                    "ujf",
                                    "luf",
                                    "ruf",
                                    "lf",
                                    "rf",
                                    "jf",
                                    "uf",
                                ]
                            )
                            + str(j)
                            + " "
                            + g.choice(["uf", "f", "ujf", "df"])
                            + str(24 - j)
                        )
                    )
            result = sorted(pool.map(test, options[: n - count]))
            count += len(result)
            print(count, result[0][:2], flush=True)
            beam = []
            seen = set()
            wins = []
            for _, v, b in result:
                if not v:
                    continue
                h, x, y, _hp, m, inv = v
                if m == 1001 or h == 0:
                    out = run(b + bytes(500))
                    if "SAVE " in out:
                        wins.append(
                            (
                                int(out.split("SAVE ")[1].splitlines()[0]),
                                b + bytes(500),
                                next(r[0] for r in rows(out) if r[1] == 91),
                            )
                        )
                    continue
                group = x // 18, y // 18, h // 60, inv // 60
                if group not in seen:
                    beam.append(b)
                    seen.add(group)
                if len(beam) >= 12:
                    break
            if wins:
                score, b, stop = min(wins)
                Path(".local/win" + str(score)).write_text(compact(b[: 2 * stop]))
                print("SAVE", score, flush=True)
                return b[: 2 * stop]
            if not beam:
                return


if __name__ == "__main__":
    file, offset, n, t, seed = sys.argv[1:]
    search(encode(Path(file).read_text())[: 2 * int(offset)], int(n), int(t), int(seed))
