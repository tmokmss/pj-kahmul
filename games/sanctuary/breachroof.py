import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from keymap import keyboard
from run import encode, rows, run
from select_run import compact

base = encode(Path("salvosave.txt").read_text())[: 2 * 6839]


def roof(q):
    i, h = q
    return base + keyboard(
        encode(
            " ".join(
                ["lujo" if i <= j < i + h else "ujo" for j in range(45)] + ["l ljo80"]
            )
        )
    )


def test(q):
    a = list(rows(run(roof(q)).split("@ 6838 ", 1)[1]))
    low = min((r for r in a if r[1] == 82), key=lambda r: r[4])
    return [low[4], q, low[:10], a[-1][:10]]


if __name__ == "__main__":
    jobs = [(i, h) for i, h in product(range(33), range(1, 34)) if i + h <= 38]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(pool.map(test, jobs))
    print(len(out), sum(r[0] < 0 for r in out), sum(r[0] < -8192 for r in out), out[:1])
    Path("breachroof.json").write_text(json.dumps(out) + "\n")
    if out[0][0] < 0:
        Path("breachroof.txt").write_text(compact(roof(out[0][1])))
