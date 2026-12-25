from orbitturn import (
    Path,
    ThreadPoolExecutor,
    compact,
    encode,
    foe,
    json,
    keyboard,
    product,
    rows,
    run,
)


def close(prefix, c):
    t, mode, n, d = c
    v = bytearray(prefix[: 2 * t] + keyboard(encode(f"{mode}f{n} {d}f{13947 - t - n}")))
    return v


def test(c):
    v = close(source, c)
    r = next(rows(run(v, False)))
    if r[7] < 3:
        return
    eyes = foe(r, 3)
    if r[16] in [400, 401]:
        a = rows(run(v).split("@ 13910 ", 1)[1])
        p = next(p for p in a if p[16] == 400)
        return [0, p[0], c, p[:19], eyes]
    return [max(1, sum(max(0, e[3] - 899) for e in eyes)), 13947, c, r[:19], eyes]


if __name__ == "__main__":
    source = encode(Path("orbitbreed.txt").read_text())
    jobs = [
        c
        for c in product(
            range(13913, 13932),
            ["rj", "l", "lj", "r"],
            range(1, 17, 2),
            ["rj", "l", "r"],
        )
        if c[0] + c[2] < 13947
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] == 0 for r in out), out[:1])
    Path("orbitwindow-search.json").write_text(json.dumps(out[:80]) + "\n")
    v = close(source, out[0][2])[: 2 * out[0][1]]
    assert keyboard(v) == v
    Path("orbitwindow.txt").write_text(compact(v))
