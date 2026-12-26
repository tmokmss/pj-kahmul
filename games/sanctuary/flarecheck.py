from driftbrakecheck import adjust, counted, encode, folder, menu, replay
from flarecoast import coast, fast, keyboard, product
from flarehalt import Path, ThreadPoolExecutor, json, rest, rows, run
from flareland import land

names = ["flarecoast", "flareland", "flarerest"]
params = (10691, 10731, 18, 1)
keys = [
    coast((10691, 10730, 15)),
    land((10691, 10729, 16, 1)),
    rest((params, 81691, "022022001")),
]


def compare(s):
    return [next(rows(run(v, False, seed=s)))[:15] for v in (fast, *keys)]


def nearby(q):
    i, j, n = q
    v = rest(((i, j, n, 1), 0, "022022001"))
    return next(rows(run(v, False)))[:17]


def control(v):
    a = list(rows(run(v)))
    r = next((p[:19] for p in a if p[1] == 82 and p[16] == 101), None)
    return [r, a[-1][:17]]


if __name__ == "__main__":
    t = []
    for name, v in zip(names, keys, strict=True):
        assert keyboard(v) == v == encode(Path(name + ".txt").read_text())
        a = list(rows(run(v)))
        story = replay(menu(adjust(v)), (folder / "door.dat").read_bytes())
        assert counted(a) == counted(story)
        t.append(story[-1][:17])
    b = list(rows(run(fast)))
    match = 1 + max(i for i in range(10784, len(b)) if a[i + 198][3:20] != b[i][3:20])
    v = keys[-1]
    plain = v[: 2 * 10731] + keyboard(encode("ljo l l")) + v[2 * 10950 :]
    resumed = v[: 2 * 10691] + fast[2 * 10691 : 2 * 10731] + v[2 * 10731 :]
    controls = [control(w) for w in [fast, plain, resumed, land(params), v]]
    jobs = list(product(range(10689, 10694), range(10729, 10734), range(16, 21)))
    seeds = range(330001, 330065)
    with ThreadPoolExecutor(4) as pool:
        fixed = dict(zip(seeds, pool.map(compare, seeds)))
        near = list(zip(jobs, pool.map(nearby, jobs)))
    print(
        t,
        match,
        controls,
        [(q, r[2]) for q, r in near if r[1] == 91],
        {(r[1], r[7]) for group in fixed.values() for r in group},
    )
    Path("flarecheck.json").write_text(
        json.dumps(
            {
                "story": t,
                "match": match,
                "controls": controls,
                "near": near,
                "fixed": fixed,
            }
        )
        + "\n"
    )
