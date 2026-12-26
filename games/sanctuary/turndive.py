import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from keymap import keyboard
from run import encode, rows, run
from turnpulse import record, turn

opts = {}
for t, q, a in json.loads(Path("turnpulse.json").read_text()):
    if t == 182:
        opts.setdefault(tuple(a[3:9]), turn(q)[: 2 * a[0]] + record[2 * 614 : 2 * 711])
bases = list(opts.values())


def dive(q):
    index, jump, hold, pause, menu, end = q
    v = bases[index] + encode("r") * (jump - 711) + keyboard(encode("rj")) * hold
    if pause:
        v += encode("r") * pause
    else:
        v = v[:-2] + keyboard(encode("rji . e"))
    v += keyboard(encode("rj")) * (end - jump - hold - pause)
    if menu:
        v = v[:-2] + keyboard(encode("rji . e"))
    else:
        v += encode("r")
    v += record[2 * 744 :]
    assert keyboard(v) == v
    return v


def test(q):
    v = dive(q)
    off = (len(v) - len(record)) // 2
    p = next(rows(run(v[: 2 * (1540 + off)], False)))
    if p[13] != 41 or p[2] >= 574:
        return
    e = next(rows(run(v, False)))
    return [e[1] != 91, e[2], q, p[:15], e[:10]]


if __name__ == "__main__":
    jobs = list(
        product(
            range(len(bases)),
            range(711, 715),
            range(1, 5),
            range(3),
            range(2),
            range(741, 745),
        )
    )
    with ThreadPoolExecutor(4) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:1])
    Path("turndive.json").write_text(json.dumps(out) + "\n")
