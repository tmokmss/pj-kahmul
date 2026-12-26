import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from keymap import keyboard
from lipverify import adjust, counted, folder, menu, replay
from pressglide import record
from run import rows, run
from turnearly import winner


def compare(s):
    out = []
    for v in (record, winner):
        a = list(rows(run(v, seed=s)))
        p = next((p for p in a if p[1] == 81), None)
        out.append(
            [
                a[1540 + len(v) // 2 - len(record) // 2][:15] if p else None,
                p[:15] if p else None,
                a[-1][:17],
            ]
        )
    return [s, out]


def control(mask):
    w = b""
    for j, (i, k, r, t) in enumerate(
        [(0, 614, 0, 615), (614, 743, 615, 744), (743, 744, 744, 747)]
    ):
        w += winner[2 * r : 2 * t] if mask & (1 << j) else record[2 * i : 2 * k]
    w += record[2 * 744 :]
    if mask == 7:
        assert w == winner
    assert keyboard(w) == w
    a = list(rows(run(w)))
    offset = (len(w) - len(record)) // 2
    return [
        mask,
        [a[i + offset][:15] for i in [747, 760, 798, 1540] if i + offset < len(a)],
        a[-1][:10],
    ]


if __name__ == "__main__":
    a = list(rows(run(winner)))
    b = replay(menu(adjust(winner)), (folder / "door.dat").read_bytes())
    assert counted(a) == counted(b) and b[-1][1:3] == [91, 5749]
    controls = list(map(control, range(8)))
    print(b[-1][:10], [(m, e[1:3]) for m, _, e in controls], flush=True)
    with ThreadPoolExecutor(4) as pool:
        seeds = list(pool.map(compare, range(397001, 397065)))
    Path("turnearlycheck.json").write_text(
        json.dumps({"story": b[-1][:17], "controls": controls, "seeds": seeds}) + "\n"
    )
