from detachrise import (
    Path,
    ThreadPoolExecutor,
    encode,
    json,
    keyboard,
    product,
    rows,
    run,
    skip,
    w,
)
from select_run import compact


def mid(c):
    n, h, u = c
    return (
        w
        + skip(n)
        + keyboard(encode(f"r6 rj{h} r uj{u} r"))
        + skip(50 - u)
        + encode("r45")
    )


def test(c):
    b = mid(c)
    r = next(rows(run(b, False)))
    if r[7] >= 40 and r[3] >= 1512 * 512:
        a = list(rows(run(b)))
        p = next((p for p in a if p[1] == 81 and p[-1].startswith("Running(900")), None)
        if p:
            return [p[2], -p[5], p[4], p[0], c]


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as pool:
        out = sorted(
            filter(
                None,
                pool.map(test, product(range(10, 23), range(13, 26), range(6, 15))),
            )
        )
    print(len(out), out[:5])
    Path("detachmid.json").write_text(json.dumps(out) + "\n")
    if out:
        Path(".local/mid.txt").write_text(compact(mid(out[0][-1])[: 2 * out[0][3]]))
