import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from highmargin import best
from run import rows, run


def missile(t):
    b = bytearray(best)
    if t:
        b[1802:1810] = bytes([8, 0]) * 4
        b[t * 2] = 136
    return b


def test(c):
    seed, t = c
    r = next(rows(run(missile(t)[:2060], False, seed=seed)))
    return seed, t, r[11:15]


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as pool:
        train = list(
            pool.map(
                test,
                (
                    (seed, t)
                    for seed in range(188001, 188065)
                    for t in range(883, 928, 2)
                ),
            )
        )
        scores = Counter(
            t
            for _, t, r in train
            if r[0] == 10 and r[1] == 2 and r[2] >= 40 and r[3] == 27
        )
        print(scores, flush=True)
        if scores:
            winner = scores.most_common(1)[0][0]
            hold = list(
                pool.map(
                    test,
                    ((seed, t) for seed in range(189001, 189129) for t in (0, winner)),
                )
            )
            print(Counter((t, r[2] >= 40) for _, t, r in hold))
        else:
            hold = []
    Path("highmissile.json").write_text(
        json.dumps({"train": train, "hold": hold}) + "\n"
    )
