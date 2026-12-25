from itertools import product

from detachlink import Path, ThreadPoolExecutor, compact, joined, json, rows, run
from keymap import keyboard

entries = json.loads(Path("detachledge.json").read_text())
anchors = [
    min((a for a in entries if a[0] == tick), key=lambda x: abs(x[1] - 1060976))
    for tick in sorted({x[0] for x in entries if x[0] < 1969})
]


def move(c):
    j, delay, leap, gap = c
    a = anchors[j]
    i = 3060 + a[4]
    b = bytearray(joined(a))
    for t in range(1310, 1310 + delay):
        b[2 * (i + t)] &= 253
    for t in range(1341, 1362):
        p = 2 * (i + t)
        jump = 64 if 1346 + leap <= t < 1350 + gap or t >= 1351 + gap else 0
        b[p] = (b[p] & 191) | jump
        b[p + 1] = (b[p + 1] & 191) | jump
    return b


def test(c):
    b = move(c)
    i = 3060 + anchors[c[0]][4]
    r = next(rows(run(b[: 2 * (i + 1480)], False)))
    if r[3] < 930 * 512 and r[12] == 3:
        p = next(rows(run(b, False)))
        return [-p[1], p[2], r[:15], c]


if __name__ == "__main__":
    print(anchors, flush=True)
    assert keyboard(move((0, 0, 0, 0))) == move((0, 0, 0, 0)) == joined(anchors[0])
    with ThreadPoolExecutor(6) as pool:
        jobs = list(
            product(
                range(min(len(anchors), 4)), range(0, 13, 2), range(-4, 4), range(-3, 4)
            )
        )
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:2])
    Path("detachcontact-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91:
        Path("detachcontact.txt").write_text(compact(move(out[0][-1])))
