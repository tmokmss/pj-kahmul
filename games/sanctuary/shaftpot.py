import json
from collections import Counter

from run import encode, rows, run
from shaftlive import Path, ThreadPoolExecutor, live, new, pilot, prefix


def compare(seed):
    keys, r = live(prefix, pilot, 2200, seed)
    if r[1] != 82:
        return seed, None, None
    b = encode(keys) + new[6798:6868]
    pot = new[10006:10440]
    road = new[6868:10006]
    out = []
    for seq in (b + road, b + pot + road):
        q = next(rows(run(seq, False, seed=seed)))
        end = (
            next(rows(run(seq + new[10440:13618], False, seed=seed)))
            if q[7] and len(seq) > len(b) + len(road)
            else None
        )
        out.append((q[:14], end[:8] if end else None))
    return seed, *out


if __name__ == "__main__":
    with ThreadPoolExecutor(5) as pool:
        out = list(pool.map(compare, range(152001, 152129)))
    for i in (1, 2):
        print(Counter((bool(z[i][0][7]), z[i][0][3] <= 900 * 512) for z in out if z[i]))
    print(Counter(z[2][1][1] for z in out if z[2] and z[2][1]))
    Path("shaftpot.json").write_text(json.dumps(out) + "\n")
