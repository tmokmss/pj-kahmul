import itertools
import json
import random
from concurrent.futures import ThreadPoolExecutor

from run import Path, encode, rows, run

base = encode(Path("divejoin.txt").read_text())[: 2 * 3469]


def test(s):
    trace = list(rows(run(base + encode(s))))[3469:]
    win = any(r[1] == 82 and r[3] < 500 * 512 for r in trace)
    band = [
        (abs(r[3] - 2464 * 512), abs(r[3] - p[3]), r[0], r[3], r[4], r[7])
        for p, r in itertools.pairwise(trace)
        if 136 * 512 <= r[4] <= 184 * 512 and (r[3] > 2464 * 512) == (s[0] == "r")
    ]
    if not band:
        return win, None
    return win, (min(band), max(x[1] for x in band), s)


if __name__ == "__main__":
    g = random.Random(987)
    report = []
    for side, back in [("r", "l"), ("l", "r")]:
        cases = []
        for _ in range(600):
            s = f"{side}{g.randint(35, 65)} {back}{g.randint(1, 20)} "
            s += " ".join(
                g.choice(
                    [
                        back,
                        back + "j",
                        back + "uj",
                        back + "dj",
                        "uj",
                        "dj",
                        side + "j",
                        back + "f",
                        ".",
                    ]
                )
                + str(g.randint(1, 18))
                for _ in range(12)
            )
            cases.append(s)
        with ThreadPoolExecutor(6) as pool:
            out = list(pool.map(test, cases))
        valid = [z for _, z in out if z]
        report.append(
            [
                side,
                len(out),
                sum(w for w, _ in out),
                len(valid),
                min(valid),
                max(valid, key=lambda z: z[1]),
            ]
        )
    print(report)
    Path("seam.json").write_text(json.dumps(report) + "\n")
