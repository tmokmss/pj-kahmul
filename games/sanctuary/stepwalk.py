from stepfinishcheck import (
    Path,
    ThreadPoolExecutor,
    json,
    keyboard,
    product,
    rows,
    run,
    step,
)


def walk(q):
    d, n, p, k = q
    v = bytearray(step)
    v[2 * 14529] = 192 + d
    v[2 * 14807 : 2 * 14814] = (
        bytes.fromhex("c2c0") * n
        + bytes.fromhex("8280")
        + bytes.fromhex("c2c0") * (6 - n)
    )
    for i in [15863, 15864]:
        v[2 * i] |= 2
    if p:
        v[2 * 15879] &= 252
    v[2 * (15910 + k)] &= 252
    del v[2 * 14848 : 2 * 14849]
    assert keyboard(v) == v
    return bytes(v)


def test(q):
    v = walk(q)
    a = list(rows(run(v[: 2 * 16034])))
    r = a[-1]
    if not a[14848][-1].startswith("Running(500"):
        return None
    end = next(rows(run(v, False)))[:17] if r[-1].startswith("WaitTicks(900") else None
    return [q, a[14848][:7], a[15938][:7], r[:17], end]


if __name__ == "__main__":
    jobs = list(product([2, 1, 0], range(1, 6), [1, 0], range(17)))
    with ThreadPoolExecutor(5) as pool:
        out = list(filter(None, pool.map(test, jobs)))
    print(
        len(out),
        sum(bool(x[-1]) for x in out),
        [x[0] for x in out if x[-1] and x[-1][1] == 91][:10],
    )
    Path("stepwalk.json").write_text(json.dumps(out) + "\n")
