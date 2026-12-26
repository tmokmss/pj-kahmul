from capsulecoast import (
    Path,
    ThreadPoolExecutor,
    change,
    encode,
    json,
    keyboard,
    product,
    rows,
    run,
    turn,
)
from storyrun import adjust, counted, folder, menu, replay


def test(q):
    f, t, d, n = q
    v = turn((f, t, 1, 1, d))
    k = 2 * (837 + t - 807 + d - 5)
    z = v[:k] + encode("l") * n + v[k:]
    assert keyboard(z) == z
    return next(rows(run(z, False)))[1:8]


def compare(s):
    return [next(rows(run(v, False, seed=s)))[1:8] for v in inputs]


if __name__ == "__main__":
    inputs = [
        encode(Path(n + ".txt").read_text()) for n in ["capsuleturn", "capsulecoast"]
    ]
    assert inputs == [turn((805, 807, 1, 1, 4)), change((1, 1, 0))]
    story = []
    for v in inputs:
        a = list(rows(run(v)))
        b = replay(menu(adjust(v)), (folder / "door.dat").read_bytes())
        assert counted(a) == counted(b)
        story.append(b[-1][:15])
    jobs = [
        q
        for q in product(range(803, 808), range(805, 810), range(1, 4), range(4))
        if q[0] < q[1]
    ]
    seeds = range(269001, 269065)
    with ThreadPoolExecutor(5) as pool:
        near = list(zip(jobs, pool.map(test, jobs)))
        out = dict(zip(seeds, pool.map(compare, seeds)))
    print(
        story,
        len(jobs),
        sum(r[0] == 91 for q, r in near),
        {r[0] for z in out.values() for r in z},
    )
    Path("capsulecoastcheck.json").write_text(
        json.dumps({"story": story, "near": near, "seeds": out}) + "\n"
    )
