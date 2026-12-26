import json
import os
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from flarecheck import adjust, counted, folder, menu, replay
from keymap import keyboard
from mesahovercheck import approach_press, best
from mesahoversave import save
from run import encode, rows, run

fast = encode(Path("mesahoverfast.txt").read_text())
edits = ((11193, 132), (11327, 136), (11493, 136))
paths = [(best, 10981), (fast, 11190)]


def control(mask):
    v = save(
        ([x for i, x in enumerate(edits) if mask & (1 << i)], 5 if mask & 8 else 0)
    )
    a = list(rows(run(v)))
    return [
        mask,
        next((r[:17] for r in a if r[1] == 82 and r[16] == 501), None),
        a[-1][:17],
    ]


def trial(s):
    result, state = approach_press(s, paths)
    if state is None:
        return result
    start, u = state
    stats = []
    for w, i in paths:
        z = u[: 2 * start[0]] + w[2 * i :]
        a = list(rows(run(z, seed=s)))
        assert a[start[0]] == start
        hit = next((r[:17] for r in a if r[1] == 82 and r[16] == 501), None)
        stats.append([hit, a[-1][:17]])
    i = start[0] + 11604 - 11190
    if len(a) > i and a[i][15] > 0 and a[i][7] > 0:
        b = list(rows(run(z[: 2 * i] + keyboard(encode("uf400")), seed=s)))
        assert b[i] == a[i]
        extra = [
            a[i][:17],
            next((r[:17] for r in b if r[1] == 82 and r[16] == 501), None),
            b[-1][:17],
        ]
    else:
        extra = None
    return result + [start[:17], stats, extra]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    assert fast == save((edits, 5)) and keyboard(fast) == fast
    a = list(rows(run(fast)))
    b = replay(menu(adjust(fast)), (folder / "door.dat").read_bytes())
    assert counted(a) == counted(b) and b[-1][1:3] == [91, 5799]
    with ThreadPoolExecutor(3) as pool:
        controls = list(pool.map(control, range(16)))
        print(
            b[-1][:17],
            [(t[0], t[-1][2]) for t in controls if t[-1][1] == 91],
            flush=True,
        )
        out = list(pool.map(trial, range(342001, 342065)))
    print(len(out), sum(len(t) >= 4 for t in out), sum(len(t) == 7 for t in out))
    for i in range(2):
        print(
            {t[1][i][1] for t in out},
            sum(len(t) >= 4 and bool(t[3][i][0]) for t in out),
            sum(len(t) == 7 and bool(t[5][i][0]) for t in out),
        )
    print(
        sum(len(t) == 7 and bool(t[6]) for t in out),
        sum(len(t) == 7 and bool(t[6]) and bool(t[6][1]) for t in out),
    )
    Path("mesahoverfastcheck.json").write_text(
        json.dumps({"story": b[-1][:17], "controls": controls, "seeds": out}) + "\n"
    )
