import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from archpixel import coast
from keymap import keyboard
from run import rows, run
from select_run import compact


def omit(q):
    control, k = q
    z = bytearray(coast(control))
    if k:
        assert z[2 * k] & 128
        z[2 * k] &= 127
        z[2 * k + 1] &= 127
    assert keyboard(z) == z
    return bytes(z)


def test(q):
    a = next(rows(run(omit(q), False)))
    return [-a[1], a[2], q, a[:15]]


if __name__ == "__main__":
    failed = {}
    for _, _, q, hits, _ in json.loads(Path("archpixel-search.json").read_text()):
        if q[0][0] >= 5:
            failed.setdefault((tuple(hits), q[0][1][0]), q)
    jobs = []
    for control in failed.values():
        z = coast(control)
        jobs.append((control, 0))
        jobs.extend((control, k) for k in range(9360, 9457) if z[2 * k] & 128)
    with ThreadPoolExecutor(3) as pool:
        out = sorted(pool.map(test, jobs))
    Path("archreshoot-search.json").write_text(json.dumps(out) + "\n")
    print(len(jobs), sum(r[0] == -91 for r in out), out[:1])
    if out and out[0][0] == -91:
        Path("archreshoot.txt").write_text(compact(omit(out[0][2])))
