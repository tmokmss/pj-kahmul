import json
import os
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from buteadapt import compare, new, rows, run
from buteback import jump
from buteretreat import setup


def check(s):
    x = compare(s)
    state = setup(x)
    if state is None:
        return [x, None, None]
    _, b, wait, r = state
    a = list(rows(run(b + new[19448:], seed=s)))
    same = [t for t in a if r[0] <= t[0] <= r[0] + wait + 84]
    return [x, jump((state, 36, 12)), [same[-1][:15], min(t[3] for t in same)]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    with ThreadPoolExecutor(2) as pool:
        data = list(pool.map(check, range(286001, 286065)))
    ok = [(y, z) for x, y, z in data if y]
    print(
        sum(len(x) > 4 for x, _, _ in data),
        len(ok),
        sum(y[6][7] > 0 and y[7] < 640 * 512 for y, z in ok),
        sum(z[0][7] > 0 and z[1] < 640 * 512 for y, z in ok),
    )
    Path("buteholdout.json").write_text(json.dumps(data) + "\n")
