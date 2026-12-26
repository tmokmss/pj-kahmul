import json
from pathlib import Path

from keymap import keyboard
from orbitlastjet import last
from run import encode, rows, run
from select_run import compact

q = (15296, 15298, 15302, 0)
v = last(q)
if __name__ == "__main__":
    assert keyboard(v) == v
    out = json.loads(Path("orbitlastjet.json").read_text())
    print(len(out), sum(r[-1][1] == 91 for r in out))
    a = list(rows(run(v)))
    print(a[-1][:17])
    end = next(r[0] for r in a if r[1] == 91)
    text = compact(v[: 2 * end])
    assert encode(text) == v[: 2 * end]
    Path("orbitfinishjet.txt").write_text(text)
