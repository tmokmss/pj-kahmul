import json
from pathlib import Path

from inputspace import base
from run import encode, rows, run
from select_run import compact


def keyboard(data):
    v = bytearray(data)
    for i in range(0, len(v), 2):
        v[i + 1] |= (v[i] & 192) | ((v[i] & 32) >> 1)
        v[i] |= (v[i + 1] & 192) | ((v[i + 1] & 16) << 1)
    return bytes(v)


if __name__ == "__main__":
    v = bytearray(base)
    for i in range(4568, 4607):
        assert v[2 * i] in (0, 128)
        v[2 * i] = 0
    standard = keyboard(v)
    orig = run(base)
    assert run(standard) == orig
    a = list(rows(orig))
    b = list(rows(run(keyboard(base))))
    first = next(i for i, (x, y) in enumerate(zip(a, b)) if x != y)
    Path("keyboard.txt").write_text(compact(standard))
    assert keyboard(encode(Path("keyboard.txt").read_text())) == standard
    Path("keymap.json").write_text(
        json.dumps({"old": a[first], "mapped": b[first], "end": b[-1][:9]}) + "\n"
    )
