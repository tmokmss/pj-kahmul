import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from coastjoin import encode, flight, other, rows, run
from storyrun import adjust, counted, folder, keyboard, menu, replay


def inputs(q):
    o, brake, delay = q
    hit, land, c, r = o
    b = flight(c)
    b = other[:14418] + b[14416:] + encode("ljo") * (r[0] - len(b) // 2)
    n = 1865 - (1832 - hit) - land + delay
    b += encode(f"ljo2 l ljo l ljo{n - 5 - brake} r{brake}")
    b += other[14702:15022] + other[15022 + 2 * delay :]
    return b


def test(q):
    t = next(rows(run(inputs(q), False)))
    return [-t[1], t[2], q, t[:15]]


if __name__ == "__main__":
    options = [
        o
        for o in json.loads(Path("firstcoast-search.json").read_text())
        if not o[2][-1] and o[1] < 9999
    ][:10]
    jobs = [
        (o, brake, delay)
        for o in options
        for brake in range(11, 20)
        for delay in range(0, 17, 2)
        if 1865 - (1832 - o[0]) - o[1] + delay > 5 + brake
    ]
    with ThreadPoolExecutor(4) as pool:
        out = sorted(pool.map(test, jobs))
    print(len(jobs), sum(r[0] == -91 for r in out), out[:1])
    Path("coastcontrol.json").write_text(json.dumps(out) + "\n")
    b = inputs(out[0][2])
    v = menu(adjust(b))
    assert keyboard(b) == b and keyboard(v) == v
    a = list(rows(run(b)))
    t = replay(v, (folder / "door.dat").read_bytes())
    assert a[-1][1:3] == t[-1][1:3] == [91, 5918] and counted(a) == counted(t)
    print(a[-1][:8], t[-1][:8])
