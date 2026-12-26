import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from curlycarry import best
from curlyeighth import charged, salvo
from driftpair import crossing, retry, switches
from flarecheck import adjust, counted, folder, menu, replay
from keymap import keyboard
from ridgebrace import adapt
from run import encode, rows, run

fast = encode(Path("volleyfinish.txt").read_text())


def compare(s):
    fixed = [next(rows(run(w, False, seed=s)))[:17] for w in (best, fast)]
    d, v = crossing((s, 0, 11))
    choices = [(d[2], v)]
    for i in sorted({k for k, hit, x in switches(list(rows(run(v, seed=s))), v)}):
        w, a = retry(s, v, i)
        choices.append((a[-1][:15], w))
    entry, keys = max(choices, key=lambda p: (p[0][1] == 82, p[0][7], -p[0][2]))
    out = [s, fixed, entry]
    if entry[1] != 82:
        return out
    z = fast[:7480] + keys[4472:] + adapt(entry, (36, 1, 1, 8))
    a = list(rows(run(z, seed=s)))
    hit = next((r for r in a if re.search(r"\|322,864,184,\d+,2\b", r[-1])), None)
    if not hit:
        return out
    out.append(hit[:15])
    t = next((r for r in a if r[2] == hit[2] + 55 and r[1] == 82), None)
    if not t or t[11] != 10:
        return out
    out.append(t[:15])
    for w in (best, fast):
        b = list(rows(run(z[: 2 * t[0]] + w[2 * 11154 :], seed=s)))
        assert b[t[0]] == t
        out.append(
            [
                *[
                    next(
                        (
                            r[:15]
                            for r in b
                            if re.search(rf"\|322,{x},{y},\d+,2\b", r[-1])
                        ),
                        None,
                    )
                    for x, y in [(672, 200), (336, 184)]
                ],
                b[-1][:17],
            ]
        )
    return out


if __name__ == "__main__":
    assert fast == keyboard(fast) == salvo((17683, 0, 25))[: len(fast)]
    a = list(rows(run(fast)))
    b = replay(menu(adjust(fast)), (folder / "door.dat").read_bytes())
    assert counted(a) == counted(b) and b[-1][1:3] == [91, 5787]
    os.environ["HAZARDS"] = "1"
    controls = []
    for w in (best, charged, fast, best[: 2 * 17753] + fast[2 * 17753 :]):
        c = list(rows(run(w)))
        controls.append([c[12698][:17], c[17754][:17], c[-1][:17]])
    print(b[-1][:17], [(p[14], q[14], r[1:3]) for p, q, r in controls], flush=True)
    with ThreadPoolExecutor(4) as pool:
        out = list(pool.map(compare, range(352001, 352065)))
    print(
        {p[1] for t in out for p in t[1]},
        sum(t[2][1] == 82 for t in out),
        sum(len(t) >= 4 for t in out),
        sum(len(t) == 7 for t in out),
        [
            [sum(len(t) == 7 and bool(t[i][j]) for t in out) for j in (0, 1)]
            for i in (5, 6)
        ],
    )
    Path("volleyfinishcheck.json").write_text(
        json.dumps({"story": b[-1][:17], "controls": controls, "seeds": out}) + "\n"
    )
