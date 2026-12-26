from mesatwin import Path, ThreadPoolExecutor, edit, json, keyboard, product, rows, run
from storyrun import adjust, counted, encode, folder, menu, replay


def trial(q):
    g, i, j = q
    v = edit(((9121, 9149, 9153, 4), g, i, j))
    assert keyboard(v) == v
    return next(rows(run(v, False)))[1:8]


def pair(s):
    return [next(rows(run(v, False, seed=s)))[1:8] for v in inputs]


if __name__ == "__main__":
    inputs = [encode(Path(n + ".txt").read_text()) for n in ["pairedcoast", "mesatwin"]]
    assert inputs[1] == edit(((9121, 9149, 9153, 4), 3, 9781, 9800))
    a = list(rows(run(inputs[1])))
    t = replay(menu(adjust(inputs[1])), (folder / "door.dat").read_bytes())
    assert counted(a) == counted(t)
    jobs = list(product(range(1, 6), range(9779, 9784), range(9798, 9803)))
    seeds = range(265001, 265065)
    with ThreadPoolExecutor(5) as pool:
        near = list(zip(jobs, pool.map(trial, jobs)))
        out = dict(zip(seeds, pool.map(pair, seeds)))
    print(
        t[-1][:8],
        sum(r[0] == 91 for q, r in near),
        {r[0] for z in out.values() for r in z},
    )
    Path("mesatwincheck.json").write_text(
        json.dumps({"story": t[-1][:15], "near": near, "seeds": out}) + "\n"
    )
