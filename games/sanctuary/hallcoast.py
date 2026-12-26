from detach import off, on
from presselbow import encode, keyboard, winner
from pressplunge import Path, ThreadPoolExecutor, json, product, rows, run


def coast(q):
    i, n, door = q
    w = (
        winner[: 2 * i]
        + keyboard(encode("rji"))
        + off
        + encode("r") * n
        + keyboard(encode("ri"))
        + on
        + encode("r") * (door - i - n - 2)
        + encode("d")
        + winner[2 * 14359 :]
    )
    assert keyboard(w) == w
    return w


def test(q):
    w = coast(q)
    i = len(w) // 2 - (len(winner) // 2 - 14359)
    r = next(rows(run(w[: 2 * i], False)))
    if r[22] != 7:
        return
    p = next(rows(run(w, False)))
    return [p[1] != 91, p[2], q, r[:15], p[:15]]


if __name__ == "__main__":
    jobs = [
        q
        for q in product(range(14343, 14356), range(6), range(14355, 14361))
        if q[0] + q[1] + 2 <= q[2]
    ]
    with ThreadPoolExecutor(3) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:2])
    Path("hallcoast-search.json").write_text(json.dumps(out) + "\n")
    from select_run import compact

    file = Path("hallcoast.txt")
    v = coast((14350, 3, 14356))
    if not file.exists():
        file.write_text(compact(v))
    assert encode(file.read_text()) == v
