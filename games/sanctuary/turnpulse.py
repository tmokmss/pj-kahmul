import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from keymap import keyboard
from pressglide import record
from run import encode, rows, run


def turn(q):
    end, hold, up, wait = q
    v = record[: 2 * 568] + keyboard(encode("rj")) * (end - 568)
    if hold:
        v += keyboard(encode("rji . e"))
    else:
        v += encode("r")
    v += keyboard(encode("ruj")) * (up - 1)
    if wait == 0:
        v += keyboard(encode("ruji . e"))
    else:
        v += keyboard(encode("ruj")) + encode("r") * wait
    return v + keyboard(encode("rj")) * 25


def test(q):
    v = turn(q)
    p = next(rows(run(v, False)))
    if p[3] < 184 * 512:
        return
    a = next((p for p in rows(run(v)) if p[-1].startswith("Running(900,")), None)
    if a is None or a[2] > 183:
        return
    return [a[2], q, a[:10]]


if __name__ == "__main__":
    jobs = list(product(range(584, 594), range(2), range(10, 19), range(6)))
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:2])
    Path("turnpulse.json").write_text(json.dumps(out) + "\n")
