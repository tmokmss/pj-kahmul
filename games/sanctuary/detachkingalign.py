from itertools import combinations

from detachking import Path, ThreadPoolExecutor, compact, json, king, rows, run, winner
from keymap import keyboard


def offsets():
    states = {}
    for width in range(5):
        for times in combinations(range(23, 39), width):
            x = 0
            speed = 0
            for i in range(39):
                if i not in times and speed < 812:
                    speed += 34
                else:
                    speed = max(0, speed - 51)
                if speed > 51:
                    x += speed
            if speed == 816:
                for wait in range(30):
                    states.setdefault(207152 - x + 32 * wait, (times, wait))
    return states


def align(c):
    i, keys, stops, h = c
    b = bytearray(king(keys)[: 2 * i] + winner[22794:])
    for j in range(39):
        p = 2 * (i + 991 + j)
        b[p] = b[p] & 252 | (0 if j in stops else 2)
    for j in range(h):
        p = 2 * (i + 1030 + j)
        b[p] = b[p] & 252 | (1 if not j else 0)
    assert keyboard(b) == b
    return b


def test(c):
    b = align(c)
    a = list(rows(run(b)))
    r = a[c[0] + 1059]
    return [-a[-1][1], a[-1][2], r[3:7], c]


if __name__ == "__main__":
    choices = offsets()
    jobs = [
        (i, k, *choices[x])
        for _, _, t, x, i, k in json.loads(Path("detachking-search.json").read_text())
        if x in choices
    ]
    print(len(choices), len(jobs), flush=True)
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, jobs))
    print(sum(r[0] == -91 for r in out), out[:2])
    Path("detachkingalign-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91:
        Path("detachkingalign.txt").write_text(compact(align(out[0][-1])))
