import json
from pathlib import Path

from crowntailsave import save
from keymap import keyboard
from run import encode, rows, run
from select_run import compact

v = save((5819, 15133, 15241, 15246))
if __name__ == "__main__":
    a = json.loads(Path("crowntailsave.json").read_text())
    assert not a[0][0] and v == save(a[0][2])
    assert keyboard(v) == v
    end = next(r for r in rows(run(v)) if r[1] == 91)
    print(end[:17], sum(not t[0] and t[1] == 5807 for t in a))
    data = v[: 2 * end[0]]
    assert encode(compact(data)) == data
    Path("crowntailfinish.txt").write_text(compact(data))
