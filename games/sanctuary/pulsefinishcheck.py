from pulseend import Path, ThreadPoolExecutor, base, encode, json, keyboard, rows, run
from ridgeballos import route
from ridgecovercheck import adjust, best, counted, folder, menu, product, replay

new = encode(Path("pulsefinish.txt").read_text())


def shift(q):
    z = bytearray(new)
    for k, offset in zip((14885, 14893, 14899), q, strict=True):
        i = 2 * k
        m = i + 2 * offset
        z[i : i + 2], z[m : m + 2] = z[m : m + 2], z[i : i + 2]
    assert keyboard(z) == z
    return next(rows(run(z, False)))[:17]


def travel(s):
    return route(s, new, lambda v, b: v)


def seed(s):
    return [next(rows(run(v, False, seed=s)))[:15] for v in (best, new)]


if __name__ == "__main__":
    assert base[: len(new)] == new == keyboard(new)
    a = list(rows(run(new)))
    t = replay(menu(adjust(new)), (folder / "door.dat").read_bytes())
    assert counted(a) == counted(t)
    print(t[-1][:15], flush=True)
    jobs = list(product(range(-2, 3), repeat=3))
    seeds = range(321001, 321065)
    with ThreadPoolExecutor(4) as pool:
        near = list(zip(jobs, pool.map(shift, jobs)))
        fixed = dict(zip(seeds, pool.map(seed, seeds)))
        cases = [319003, 319006, 319016, 319020, 319044, 320024]
        adapted = dict(zip(cases, pool.map(travel, cases)))
    print(
        sum(r[1] == 91 for q, r in near),
        sum(r[1] == 91 and r[2] == 5837 for q, r in near),
        {(r[1], r[7]) for pair in fixed.values() for r in pair},
        [(s, r[-1][1:3], r[-1][15]) for s, r in adapted.items()],
    )
    Path("pulsefinishcheck.json").write_text(
        json.dumps(
            {"story": t[-1][:17], "near": near, "fixed": fixed, "adapted": adapted}
        )
        + "\n"
    )
