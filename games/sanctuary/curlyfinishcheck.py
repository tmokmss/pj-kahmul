import json
import os
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from curlycarry import best, keyboard, rows, run
from curlypulsecheck import new
from driftcarry import trial as carry
from flarecheck import adjust, counted, folder, menu, replay
from flarewing import data, trial
from run import encode


def compare(s):
    fixed = [next(rows(run(w, False, seed=s)))[:17] for w in (new, best)]
    r = carry(s)
    entry, _, press = r[4]
    out = [s, fixed, entry, press]
    if not press:
        return out
    _, keys, a = trial(r, data["search"][0])
    out.append(a[-1][:17])
    start = next((t for t in a if t[1] == 87 and "340,448,298,1000,11" in t[-1]), None)
    if not start:
        return out
    prefix = best[: 2 * 3740] + keys[2 * 2236 : 2 * start[0]]
    aligned = []
    for w in (new, best):
        z = prefix + w[2 * 15839 :]
        b = list(rows(run(z, seed=s)))
        p = b[len(prefix) // 2]
        assert p[2] + 8 == start[2] and p[3:20] == start[3:20]
        hit = next(
            (t[:19] for t in b if t[1] == 87 and t[24] and t[16] in (221, 222)), None
        )
        aligned.append([hit, b[-1][:19]])
    return out + [p[:19], aligned]


if __name__ == "__main__":
    assert best == keyboard(best) == encode(Path("curlyfinish.txt").read_text())
    a = list(rows(run(best)))
    b = replay(menu(adjust(best)), (folder / "door.dat").read_bytes())
    assert counted(a) == counted(b) and b[-1][1:3] == [91, 5790]
    assert (
        next(t[0] for t in a if t[1] == 87 and "340,448,298,1000,11" in t[-1]) == 15839
    )
    os.environ["HAZARDS"] = "1"
    with ThreadPoolExecutor(4) as pool:
        out = list(pool.map(compare, range(351001, 351065)))
    print(
        b[-1][:17],
        {v[1] for t in out for v in t[1]},
        sum(t[2][1] == 82 for t in out),
        sum(bool(t[3]) for t in out),
        sum(len(t) == 7 for t in out),
        [sum(len(t) == 7 and bool(t[6][i][0]) for t in out) for i in range(2)],
    )
    Path("curlyfinishcheck.json").write_text(
        json.dumps({"story": b[-1][:17], "seeds": out}) + "\n"
    )
