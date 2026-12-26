from shaftcross import (
    Path,
    ThreadPoolExecutor,
    base,
    json,
    keyboard,
    product,
    rows,
    run,
    shoot,
)
from storyrun import adjust, counted, encode, folder, menu, replay


def trial(q):
    t, s, j = q
    v = bytearray(shoot((1, 3, t, s, 2)))
    for i in range(6111, 6125):
        v[2 * i] = (v[2 * i] & 252) | (2 if i < 6111 + j else 1)
    return next(rows(run(v[:13200] + base[2 * 6814 :], False)))[1:8]


def pair(seed):
    return [next(rows(run(v, False, seed=seed)))[1:8] for v in (base, b)]


if __name__ == "__main__":
    b = encode(Path("shaftcross.txt").read_text())
    assert b == keyboard(b) == shoot((1, 3, 5840, 5878, 2))[:13200] + base[2 * 6814 :]
    a = list(rows(run(b)))
    t = replay(menu(adjust(b)), (folder / "door.dat").read_bytes())
    assert counted(a) == counted(t)
    jobs = list(product(range(5838, 5843), range(5876, 5881), range(6, 11)))
    seeds = range(268001, 268065)
    with ThreadPoolExecutor(5) as pool:
        near = list(zip(jobs, pool.map(trial, jobs)))
        out = dict(zip(seeds, pool.map(pair, seeds)))
    print(
        t[-1][:8],
        sum(r[0] == 91 for q, r in near),
        {r[0] for z in out.values() for r in z},
    )
    Path("shaftcrosscheck.json").write_text(
        json.dumps({"story": t[-1][:15], "near": near, "seeds": out}) + "\n"
    )
