import json
import os
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from curlypulsecheck import fast, new
from driftpair import crossing
from run import encode, rows, run

seven = encode(Path("curlyseven.txt").read_text())
paths = [(fast, 2236), (new, 3740), (seven, 3524)]


def compare(s):
    _, v = crossing((s, 0, 11))
    suffix = v[4472:]
    result = []
    for w, i in paths:
        a = list(rows(run(w[: 2 * i] + suffix, seed=s)))[i:]
        if i == 2236:
            ref = a
        else:
            assert len(ref) == len(a)
            assert all(
                x[2] - 8 == y[2]
                and x[1] == y[1]
                and x[3:20] == y[3:20]
                and x[21:] == y[21:]
                for x, y in zip(ref, a)
            )
        result.append(a[-1][:15])
    return result


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    seeds = range(350001, 350065)
    with ThreadPoolExecutor(3) as pool:
        data = dict(zip(seeds, pool.map(compare, seeds)))
    print(len(data), sum(r[0][1] == 82 for r in data.values()))
    Path("curlycross.json").write_text(json.dumps(data) + "\n")
