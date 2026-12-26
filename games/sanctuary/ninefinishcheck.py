import json
import os
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from driftcarry import trial as carry
from flarecheck import adjust, counted, folder, menu, replay
from flarewing import data, trial
from run import encode
from volleynine import fast, keyboard, ninth, rows, run

nine = encode(Path("ninefinish.txt").read_text())


def control(mask):
    v = bytearray(fast)
    for j, i in enumerate([14359, 15938]):
        if mask >> j & 1:
            v[2 * i] &= 127
            v[2 * i + 1] &= 127
    if mask & 4:
        v[2 * 17845 :] = nine[2 * 17845 :]
    assert keyboard(v) == v
    a = list(rows(run(v + bytes(80))))
    return [
        mask,
        [a[i][:17] for i in (14360, 15938, 15939, 15943, 16033, 17754) if i < len(a)],
        a[-1][:17],
    ]


def passage(s, inputs, marks):
    fixed = [next(rows(run(v, False, seed=s)))[:17] for v in inputs]
    r = carry(s)
    entry, _, press = r[4]
    out = [s, fixed, entry, press]
    if not press:
        return out
    _, keys, a = trial(r, data["search"][0])
    start = next((t for t in a if t[1] == 88), None)
    if not start:
        return out
    prefix = nine[:7480] + keys[4472 : 2 * start[0]]
    out.append(start[:17])
    for w in inputs:
        z = prefix + w[2 * 13885 :]
        b = list(rows(run(z, seed=s)))
        p = b[len(prefix) // 2]
        assert p[2] + 8 == start[2] and p[3:20] == start[3:20]
        out.append(
            [
                [
                    b[len(prefix) // 2 + i - 13885][:17]
                    for i in marks
                    if len(prefix) // 2 + i - 13885 < len(b)
                ],
                b[-1][:17],
            ]
        )
    return out


def compare(s):
    return passage(s, (fast, nine), (14360, 15938, 15939, 15943, 16033))


if __name__ == "__main__":
    assert nine == keyboard(nine) == ninth((17753, 29, 0))[: len(nine)]
    a = list(rows(run(nine)))
    b = replay(menu(adjust(nine)), (folder / "door.dat").read_bytes())
    assert counted(a) == counted(b) and b[-1][1:3] == [91, 5786]
    controls = list(map(control, range(8)))
    print(b[-1][:17], [(r[0], r[2][1:3]) for r in controls], flush=True)
    os.environ["HAZARDS"] = "1"
    with ThreadPoolExecutor(4) as pool:
        out = list(pool.map(compare, range(353001, 353065)))
    print(
        {p[1] for t in out for p in t[1]},
        sum(t[2][1] == 82 for t in out),
        sum(bool(t[3]) for t in out),
        sum(len(t) == 7 for t in out),
    )
    Path("ninefinishcheck.json").write_text(
        json.dumps({"story": b[-1][:17], "controls": controls, "seeds": out}) + "\n"
    )
