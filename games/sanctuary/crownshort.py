import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from crownfourcheck import adjust, counted, folder, menu, remove, replay, rows, run
from select_run import compact


def candidate(mask):
    return remove([i for i in range(20) if not mask >> i & 1])


def test(mask):
    v = candidate(mask)
    e = next(rows(run(v, False)))
    return [-e[1], e[2], mask.bit_count(), mask, e[:17]]


if __name__ == "__main__":
    a = json.loads(Path("crownfourcheck.json").read_text())["removed"]
    keep = [q[0] for q, r in a if len(q) == 1 and r[1] != 91]
    jobs = [
        sum(1 << x for j, x in enumerate(keep) if m >> j & 1)
        for m in range(1 << len(keep))
    ]
    with ThreadPoolExecutor(4) as pool:
        out = sorted(pool.map(test, jobs))
    print(keep, len(out), sum(r[0] == -91 for r in out), out[:1])
    v = candidate(out[0][3])
    t = replay(menu(adjust(v)), (folder / "door.dat").read_bytes())
    assert counted(t) == counted(list(rows(run(v))))
    print(t[-1][:15])
    Path("crownshort-search.json").write_text(json.dumps(out) + "\n")
    Path("crownshort.txt").write_text(compact(v))
