import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from highmargin import best
from run import rows, run


def shoot(t):
    b = bytearray(best)
    b[2 * t : 1670] = bytes([1, 0]) * (835 - t)
    return b


def test(c):
    seed, t = c
    r = next(rows(run(shoot(t)[:2060], False, seed=seed)))
    return seed, t, r[11:15]


if __name__ == "__main__":
    assert shoot(831) == best
    with ThreadPoolExecutor(6) as pool:
        train = list(
            pool.map(
                test,
                ((seed, t) for seed in range(185001, 185065) for t in range(819, 836)),
            )
        )
        scores = Counter(
            {
                t: sum(
                    1
                    for _, a, r in train
                    if t == a and r[0] == 10 and r[1] == 2 and r[2] >= 40 and r[3] == 28
                )
                for t in range(819, 836)
            }
        )
        print(scores, flush=True)
        winner = scores.most_common(1)[0][0]
        hold = list(
            pool.map(
                test,
                ((seed, t) for seed in range(187001, 187129) for t in (831, winner)),
            )
        )
        print(Counter((t, r[2] >= 40) for _, t, r in hold))
    Path("highxp.json").write_text(json.dumps({"train": train, "hold": hold}) + "\n")
