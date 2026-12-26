from pathlib import Path

from arcinvert import aim, base
from keymap import keyboard
from run import rows, run
from select_run import compact

v = bytearray(aim((11326, 11341))[:22722] + base[22734:])
v[22719] |= 2
assert keyboard(v) == v
if __name__ == "__main__":
    a = list(rows(run(v + bytes(200))))
    print(a[-1][:17])
    end = next(r[0] for r in a if r[1] == 91)
    w = (v + bytes(200))[: 2 * end]
    print(end, next(rows(run(w, False)))[:17])
    Path("arcfinish.txt").write_text(compact(w))
