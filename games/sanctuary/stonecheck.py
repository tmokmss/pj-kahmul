import json
from collections import Counter

from adaptive import pilot
from run import encode, rows, run
from stonepilot import Path, ThreadPoolExecutor, base, controller, live, prefix

win = encode(Path("stonecarry.txt").read_text())
front = controller((0, 1, 0, 0))


def combined(r, actions):
    return front(r, actions) if len(actions) < 471 else pilot(r, actions)


def trial(seed):
    fixed = [next(rows(run(b, False, seed=seed)))[:8] for b in (base, win)]
    adaptive = []
    for decide in (pilot, combined):
        keys, r = live(prefix, decide, 2200, seed)
        end = None
        if r[1] == 82:
            end = next(rows(run(encode(keys) + win[6764:], False, seed=seed)))[:8]
        adaptive.append((r[:8], end))
    return seed, *fixed, *adaptive


if __name__ == "__main__":
    assert encode(live(prefix, front, 471)[0]) == win[:4394]
    with ThreadPoolExecutor(5) as pool:
        out = list(pool.map(trial, range(158001, 158129)))
    for i in (1, 2):
        print(Counter(z[i][1] for z in out))
    for i in (3, 4):
        hits = [z[i] for z in out if z[i][0][1] == 82]
        print(
            len(hits),
            min(r[2] for r, t in hits),
            sum(r[7] >= 40 for r, t in hits),
            Counter(t[1] for r, t in hits),
        )
    Path("stonecheck.json").write_text(json.dumps(out) + "\n")
