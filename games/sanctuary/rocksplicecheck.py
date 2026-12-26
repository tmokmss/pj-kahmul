from itertools import product

from rocksplice import Path, ThreadPoolExecutor, encode, json, rows, run, splice
from storyrun import adjust, counted, folder, keyboard, menu, replay


def trial(q):
    i, j, u, h = q
    v = splice(((i, j, u, h), 4499))
    if len(v) != len(b):
        return None
    assert keyboard(v) == v
    return next(rows(run(v, False)))[1:8]


def seedtest(s):
    return next(rows(run(b, False, seed=s)))[1:8]


if __name__ == "__main__":
    b = encode(Path("rocksplice.txt").read_text())
    assert b == splice(((3980, 27, 1, 45), 4499))
    a = list(rows(run(b)))
    t = replay(menu(adjust(b)), (folder / "door.dat").read_bytes())
    assert counted(a) == counted(t)
    jobs = list(product(range(3978, 3983), range(25, 30), range(3), range(43, 48)))
    seeds = range(266001, 266065)
    with ThreadPoolExecutor(5) as pool:
        near = [(q, r) for q, r in zip(jobs, pool.map(trial, jobs)) if r]
        out = dict(zip(seeds, pool.map(seedtest, seeds)))
    print(
        t[-1][:8],
        len(near),
        sum(r[0] == 91 for q, r in near),
        {r[0] for r in out.values()},
    )
    Path("rocksplicecheck.json").write_text(
        json.dumps({"story": t[-1][:15], "near": near, "seeds": out}) + "\n"
    )
