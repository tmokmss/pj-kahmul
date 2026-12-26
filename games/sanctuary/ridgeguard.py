from ridgelanding import (
    Path,
    ThreadPoolExecutor,
    encode,
    json,
    keyboard,
    land,
    product,
    rows,
    run,
    score,
    setup,
)


def defend(w, k, q):
    right, up, side, turn = q
    seq = f"rq r{right} uf{up} {turn} f{side} uf60 f60 uf60 f60 lf60"
    return w[: 2 * (k + 785)] + keyboard(encode(seq))


def test(q):
    v = defend(w, k, q)
    a = list(rows(run(v, seed=316003).split(f"@ {k + 780} ", 1)[1]))
    return [-a[-1][2], q, a[-1][:15]]


if __name__ == "__main__":
    z, k = setup(316003)
    w = land(z, k, (392, 4))
    jobs = list(
        product([2, 4, 6, 8, 10, 14], range(28, 71, 4), [25, 50, 80], ["l", "r"])
    )
    with ThreadPoolExecutor(4) as pool:
        out = sorted(pool.map(test, jobs))
    print(
        len(out),
        sum(r[0] < -3700 for r in out),
        out[:2],
        score(defend(w, k, out[0][1]), k, 316003),
    )
    Path("ridgeguard-search.json").write_text(json.dumps(out) + "\n")
