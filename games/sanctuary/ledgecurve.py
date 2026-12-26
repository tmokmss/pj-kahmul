from detach import (
    Path,
    ThreadPoolExecutor,
    encode,
    json,
    keyboard,
    off,
    on,
    product,
    rows,
    run,
)

base = encode(Path("shortexit.txt").read_text())


def glide(c):
    t, h, n = c
    v = (
        base[: 2 * t]
        + encode("ljo") * (h - 1)
        + keyboard(encode("lji"))
        + off
        + keyboard(encode("l li"))
        + on
    )
    return v + encode("l") * n + encode("ljo") * (905 - t - h - n - 2)


def test(c):
    v = glide(c)
    r = next(rows(run(v, False)))
    if r[3] < 145 * 512 and r[4] >= 559 * 512 and r[5] == -1535:
        return [r[3], c, r[:15]]


if __name__ == "__main__":
    jobs = list(product(range(837, 854), range(1, 14), range(12, 30)))
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:2])
    Path("ledgecurve-search.json").write_text(json.dumps(out) + "\n")
