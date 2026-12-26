from driftlift import (
    Path,
    ThreadPoolExecutor,
    encode,
    json,
    keyboard,
    lift,
    product,
    rows,
    run,
)

z = lift((4223, 2, 8))


def detach(v, i):
    w = v[: 2 * i] + z[2 * 5332 : 2 * 5551] + v[2 * (i + 3) :]
    assert keyboard(w) == w
    return w


src = detach(z, 5323)


def jump(q):
    n, j, f, b = q
    v = bytearray(
        src[: 2 * (5791 - n)]
        + src[2 * 5791 : 2 * 6011]
        + encode("r") * n
        + src[2 * 6011 :]
    )
    for i in range(6068, 6085):
        v[2 * i] = (v[2 * i] & 191) + 64 * (i != j)
        v[2 * i + 1] = (v[2 * i + 1] & 191) + 64 * (i != j)
    for i in range(6322, 6334):
        v[2 * i] = (v[2 * i] & 252) + (1 if b <= i < b + 6 else 2 if i < b else 0)
    w = (
        v[: 2 * (6086 - f)]
        + v[2 * 6086 : 2 * 6151]
        + keyboard(encode("rd")) * f
        + v[2 * 6151 :]
    )
    assert keyboard(w) == w
    return bytes(w)


def test(q):
    v = jump(q)
    a = list(rows(run(v[: 2 * 6820]).split("@ 6050 ", 1)[1]))
    e = next((r for r in a if r[1] == 82), None)
    return [
        e[2] if e else 9999,
        -e[7] if e else 0,
        q,
        (e or a[-1])[:15],
        a[280][:11] if len(a) > 280 else None,
    ]


if __name__ == "__main__":
    jobs = list(product(range(4), range(6069, 6081), range(9), [6322, 6324, 6326]))
    with ThreadPoolExecutor(4) as pool:
        out = sorted(pool.map(test, jobs))
    print(len(out), sum(r[0] < 1567 and r[1] == -40 for r in out), out[:1])
    Path("driftrock-search.json").write_text(json.dumps(out) + "\n")
