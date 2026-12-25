import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from blastcause import fast
from run import rows, run


def test(c):
    v = bytearray(fast)
    if len(c) == 3:
        turn, shoot, back = c
        for i in range(615, 659):
            v[2 * i] = (2 if turn <= i < back else 1) + 128 * (i == shoot)
        end = 700
    else:
        start, stop = c
        for i in range(2349, 2416):
            v[2 * i] = (v[2 * i] & ~64) + 64 * (start <= i < stop)
        end = 2417
    r = next(rows(run(v[: 2 * end], False)))
    return c, r[:15]


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as pool:
        shaft = list(
            pool.map(
                test,
                [
                    (t, s, b)
                    for t, s, b in product(
                        range(615, 623), range(640, 656), range(641, 659)
                    )
                    if s < b
                ],
            )
        )
        rock = list(pool.map(test, product(range(2349, 2360), range(2388, 2407))))
    print(len(shaft), len(rock))
    for group, ref in [(shaft, (620, 654, 656)), (rock, (2351, 2398))]:
        old = next(r for c, r in group if c == ref)
        valid = [
            (r[4] if len(c) == 3 else r[3], c)
            for c, r in group
            if r[7] >= old[7] and r[11:15] == old[11:15]
        ]
        print(old, len(valid), sorted(valid)[-3:])
    Path("blastvideo.json").write_text(
        json.dumps({"shaft": shaft, "rock": rock}) + "\n"
    )
