import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from lidcheck import best, encode, keyboard, rows, run


def test(s):
    a = list(rows(run(best[: 2 * 3200], seed=s)))
    t = next((r[0] for r in a if r[1] == 81 and r[9] == 128), None)
    data = []
    if not t:
        return data
    for delay in [0, 5, 10, 20]:
        i = t + delay
        if i + 12 >= len(a) or a[i][9] == 0:
            continue
        b = bytearray(best[: 2 * (i + 1)])
        b[-2] |= 32
        b[-1] |= 16
        b += encode("jo ejo" if b[-2] & 64 else ". e")
        b += best[(i + 1) * 2 : (i + 12) * 2]
        assert keyboard(b) == b
        q = list(rows(run(b, seed=s)))
        data.append(
            [delay, a[i][:10], a[i + 2][:10], q[i + 4][:10], a[i + 12][:10], q[-1][:10]]
        )
    return data


if __name__ == "__main__":
    seeds = range(231001, 231065)
    with ThreadPoolExecutor(4) as pool:
        data = dict(zip(seeds, pool.map(test, seeds)))
    for delay in [0, 5, 10, 20]:
        print(
            delay,
            Counter(
                (x[2][2] == x[3][2], x[3][9], x[3][7] < x[2][7], x[5][4] < x[4][4])
                for cases in data.values()
                for x in cases
                if x[0] == delay
            ),
        )
    Path("lidshock.json").write_text(json.dumps(data) + "\n")
