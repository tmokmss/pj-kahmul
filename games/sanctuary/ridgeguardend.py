from ridgeguard import (
    Path,
    ThreadPoolExecutor,
    defend,
    encode,
    json,
    keyboard,
    land,
    product,
    rows,
    run,
    setup,
)


def finish(w, q):
    t, a, b, j = q
    return w[:-120] + keyboard(
        encode(f"{t} f{a} uf{b} f{245 - a - b} lj{j} l lj50 l30 lj10 l lj50")
    )


def test(q):
    v = finish(w, q)
    a = list(rows(run(v, seed=316003).split(f"@ {k + 1100} ", 1)[1]))
    return [min(r[3] // 512 for r in a if r[7] > 0), -a[-1][2], q, a[-1][:15]]


if __name__ == "__main__":
    z, k = setup(316003)
    w = defend(land(z, k, (392, 4)), k, (2, 44, 25, "l"))
    jobs = list(product(["r", "l", "."], range(1, 103, 10), range(1, 121, 10), [5]))
    with ThreadPoolExecutor(4) as pool:
        out = sorted(pool.map(test, jobs))
    print(len(out), sum(r[0] < 320 for r in out), out[:2])
    Path("ridgeguardend-search.json").write_text(json.dumps(out) + "\n")
