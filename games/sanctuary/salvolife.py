import json
import os
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from keymap import keyboard
from run import rows, run
from salvoapply import enter_slope, hits
from salvocontrol import new


def test(s):
    out, entry = enter_slope(s)
    if not entry:
        return out
    v, i, _ = entry
    if out[2][7] < 18:
        return [*out, out[3], out[3]]
    for length in (298, 148):
        w = v[: 2 * i] + new[2 * 8197 : 2 * (8197 + length - 1)] + v[2 * (i + length) :]
        assert keyboard(w) == w
        out.append(hits(list(rows(run(w, seed=s)))))
    return out


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    with ThreadPoolExecutor(4) as pool:
        out = list(pool.map(test, range(334001, 334065)))
    same = [r for r in out if len(r) == 6]
    print(
        sum(r[1][1] == 82 for r in out),
        len(same),
        sum(r[2][7] >= 18 for r in same),
        [[sum(bool(r[i][j]) for r in same) for j in range(3)] for i in (3, 4, 5)],
    )
    Path("salvolife.json").write_text(json.dumps(out) + "\n")
