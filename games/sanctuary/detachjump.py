from detachmid import (
    Path,
    ThreadPoolExecutor,
    compact,
    encode,
    json,
    keyboard,
    mid,
    product,
    rows,
    run,
)


def route(c):
    n, h, u, k = c
    b = mid((n, h, u))
    t = len(b) // 2 - 45
    return b[: 2 * (t + k)] + keyboard(encode("rj10 r rj42"))


def test(c):
    b = route(c)
    r = next(rows(run(b, False)))
    if r[7] >= 40 and r[3] >= 1512 * 512:
        p = next(
            p for p in rows(run(b)) if p[1] == 81 and p[-1].startswith("Running(900")
        )
        return [p[2], -p[5], p[4], p[0], c]


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as pool:
        out = sorted(
            filter(
                None,
                pool.map(
                    test,
                    product(range(16, 23), range(17, 23), range(5, 11), range(5, 14)),
                ),
            )
        )
    print(len(out), out[:5])
    Path("detachjump.json").write_text(json.dumps(out) + "\n")
    if out:
        Path(".local/mid.txt").write_text(compact(route(out[0][-1])[: 2 * out[0][3]]))
