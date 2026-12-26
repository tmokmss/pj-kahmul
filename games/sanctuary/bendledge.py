from bendfall import Path, ThreadPoolExecutor, json, keyboard, product, rows, run
from bendpass import best


def ledge(q):
    release, jump, boost, d = q
    w = bytearray(
        best[: 2 * 7274]
        + bytes([66, 64]) * (release - 7274)
        + best[2 * 7289 : 2 * 7508]
    )
    w += bytes([2, 0]) * (jump - len(w) // 2)
    w += (
        bytes([66, 64]) * (boost - 1 - jump)
        + bytes([2, 0])
        + bytes([66, 64]) * (7541 - boost)
        + best[2 * 7541 : 2 * 7567]
        + bytes([d | 64, 64])
        + best[2 * 7568 :]
    )
    assert len(w) == len(best) and keyboard(w) == w
    return w


def test(q):
    w = ledge(q)
    p = next(rows(run(w[: 2 * 7585], False)))
    if p[7] >= 40 and p[3] >= 1184900 and p[4] < 90000:
        return [q, p[:15]]


if __name__ == "__main__":
    assert ledge((7289, 7516, 7532, 1)) == best
    jobs = [
        q
        for q in product(
            range(7283, 7295), range(7510, 7522), range(7526, 7539), [1, 2]
        )
        if q[1] >= q[0] + 219
    ]
    with ThreadPoolExecutor(5) as pool:
        out = list(filter(None, pool.map(test, jobs)))
    print(
        len(jobs),
        len(out),
        len({tuple(p[3:9]) for q, p in out}),
        sorted(out, key=lambda r: -r[1][3])[:3],
    )
    Path("bendledge.json").write_text(json.dumps(out) + "\n")
