import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from arcinvert import aim, base
from flarecheck import adjust, counted, folder, menu, replay
from keymap import keyboard
from ridgepresscheck import prepare
from run import encode, rows, run

new = encode(Path("arcfinish.txt").read_text())


def compare(seed):
    ends = [next(rows(run(w, False, seed=seed)))[:17] for w in (base, new)]
    d, inputs = prepare(seed)
    if not inputs:
        return [seed, ends, d[2][:15]]
    z = inputs[2] + keyboard(encode("uf460"))
    a = list(rows(run(z, seed=seed)))
    start = next((r for r in a if r[1] == 82 and r[16] == 101), None)
    if not start:
        return [seed, ends, d[2][:15], a[-1][:17]]
    out = []
    for w in [z, *[z[: 2 * start[0]] + v[21962:22900] for v in (base, new)]]:
        b = list(rows(run(w, seed=seed)))
        assert b[start[0]] == start
        hit = next((r for r in b[start[0] :] if r[16] == 501), None)
        out.append([hit[2] - start[2] if hit else None, (hit or b[-1])[:17]])
    return [seed, ends, d[2][:15], start[:17], out]


def shift(q):
    i, j, d = q
    v = bytearray(new)
    for k in (11326, 11341, i, j):
        v[2 * k] ^= 12
    v[22719] = (v[22719] & 252) | d
    return [q, next(rows(run(v, False)))[:17]]


if __name__ == "__main__":
    assert keyboard(new) == new
    a = list(rows(run(new)))
    b = replay(menu(adjust(new)), (folder / "door.dat").read_bytes())
    assert counted(a) == counted(b)
    plain = bytearray(new)
    plain[22719] &= 252
    assert run(new) == run(plain)
    controls = []
    for q in [(), (11326,), (11341,), (11326, 11341)]:
        trace = list(rows(run(aim(q)[:22734])))
        controls.append(
            [q, [trace[i][:17] for i in (11341, 11356, 11360, 11361, 11367)]]
        )
    jobs = list(product(range(11314, 11339, 3), range(11329, 11354, 3), range(4)))
    jobs = [
        q
        for q in jobs
        if q[0] < q[1] and all(new[2 * k] & 140 in (132, 136) for k in q[:2])
    ]
    with ThreadPoolExecutor(4) as pool:
        nearby = list(pool.map(shift, jobs))
        print(
            "story",
            b[-1][:10],
            "near",
            len(jobs),
            [q for q, r in nearby if r[1] == 91][:10],
            flush=True,
        )
        seeds = list(pool.map(compare, range(335001, 335065)))
    starts = [s for s in seeds if len(s) == 5]
    print(
        Counter(s[1][1][1] for s in seeds),
        len(starts),
        [[o[0] for o in s[-1]] for s in starts],
    )
    Path("arccontrol.json").write_text(
        json.dumps(
            {
                "story": b[-1][:17],
                "controls": controls,
                "nearby": nearby,
                "seeds": seeds,
            }
        )
        + "\n"
    )
