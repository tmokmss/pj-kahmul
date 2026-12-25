import json
from itertools import product
from pathlib import Path

from run import rows, run
from shelfcheck import b, base


def compare(early, stop, align):
    v = bytearray(b)
    if not early:
        v[2 * 5347 + 1] = 0
        v[2 * 5361 + 1] = 1
    if not stop:
        for i in range(5347, 5362):
            v[2 * i] |= base[2 * (i + 11)] & 128
    if not align:
        v = v[: 2 * 5453] + base[2 * 5453 :]
    if early and stop and align:
        assert v == b
    a = list(rows(run(v)))
    talk = next(
        (r[:15] for r in a if r[1] == 82 and r[-1].startswith("Running(901,")), None
    )
    return [early, stop, align, a[5354][11:15], talk, a[-1][:8]]


if __name__ == "__main__":
    out = [compare(*c) for c in product((False, True), repeat=3)]
    for e, s, a, x, y, f in out:
        print(e, s, a, x, y and y[11:15], f[1:3])
    Path("shelfcontrol.json").write_text(json.dumps(out) + "\n")
