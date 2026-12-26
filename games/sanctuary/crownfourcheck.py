import json
from concurrent.futures import ThreadPoolExecutor
from itertools import combinations
from pathlib import Path

from crownfour import aim, keyboard, rows, run, src
from crownpause import v
from crownpausecheck import adjust, counted, encode, folder, menu, replay, wing

record = aim([(14796, 136)])


def remove(q):
    z = bytearray(record)
    for i in reversed(q):
        k = 13844 + 3 * i
        assert z[2 * k] & 32
        z[2 * k : 2 * k + 6] = v[2 * (13844 + i) : 2 * (13845 + i)]
    assert keyboard(z) == z
    return bytes(z)


def test(q):
    e = next(rows(run(remove(q), False)))
    return [q, e[:17]]


def compare(seed):
    return [next(rows(run(z, False, seed=seed)))[:15] for z in (wing, record)]


if __name__ == "__main__":
    assert record == keyboard(record) == encode(Path("crownfour.txt").read_text())
    t = replay(menu(adjust(record)), (folder / "door.dat").read_bytes())
    a = list(rows(run(record)))
    assert counted(t) == counted(a)
    traces = []
    for z in [wing, src, record]:
        b = list(rows(run(z)))
        entry = next(r[0] for r in b if r[1] == 87 and r[16] == 101)
        eyes = [
            [
                j,
                [
                    int(x.split(",")[3])
                    for x in b[entry + j][-1].split("|")
                    if x.startswith("342")
                ],
            ]
            for j in range(490, 671)
        ]
        traces.append([entry, eyes, b[-1][:17]])
    jobs = [q for n in (1, 2) for q in combinations(range(20), n)]
    seeds = range(308001, 308065)
    with ThreadPoolExecutor(4) as pool:
        out = list(pool.map(test, jobs))
        data = dict(zip(seeds, pool.map(compare, seeds)))
    print(
        t[-1][:15],
        len(out),
        sum(r[1] == 91 for q, r in out),
        {(r[1], r[7]) for group in data.values() for r in group},
    )
    print([[(j, h[5]) for j, h in b if j in (554, 560, 670)] for i, b, e in traces])
    Path("crownfourcheck.json").write_text(
        json.dumps(
            {"story": t[-1][:15], "traces": traces, "removed": out, "seeds": data}
        )
        + "\n"
    )
