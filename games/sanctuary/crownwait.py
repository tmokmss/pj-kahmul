import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from keymap import keyboard
from run import encode, rows, run

base = encode(Path("hammerdrum.txt").read_text())
events = {900: (13366, 550, 200), 1000: (13955, 250, 311)}


def test(c):
    event, i, key, n = c
    start, length, act = events[event]
    b = bytearray(base[: 2 * (start + length + 18)])
    press = keyboard(encode(key))
    for j in range(i, min(i + n, len(b) // 2)):
        b[2 * j] |= press[0]
        b[2 * j + 1] |= press[1]
    track = [r for r in rows(run(b)) if r[0] >= start - 5]
    p = next((r for r in track if r[-1].startswith(f"Running({event}, 0)")), None)
    if not p:
        return [c, None, None]
    q = next(
        (
            r
            for r in track
            if r[0] > p[0] and r[16] >= act and r[-1].startswith("Ended")
        ),
        None,
    )
    if not q:
        return [c, p[:3], None]
    return [c, p[:3], [q[0] - p[0], q[2] - p[2], q[16]]]


if __name__ == "__main__":
    jobs = []
    for event, (start, length, _) in events.items():
        jobs.append((event, start, ".", 1))
        for t, d, key, n in product(
            ([0, 300, 350, 550] if event == 900 else [0, 200, 250]),
            range(-3, 4),
            ["i", "m", "im"],
            [1, 64, length + 5],
        ):
            jobs.append((event, start + t + d, key, n))
    with ThreadPoolExecutor(6) as pool:
        out = list(pool.map(test, jobs))
    for e in events:
        print(e, Counter(str(r[2]) for r in out if r[0][0] == e))
    Path("crownwait.json").write_text(json.dumps(out) + "\n")
