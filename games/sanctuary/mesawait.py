from mesalink import (
    Path,
    ThreadPoolExecutor,
    join,
    json,
    keyboard,
    product,
    rows,
    run,
    selected,
)
from select_run import compact

base = join((0, 8638, 8649))


def wait(c):
    i, n, aim = c
    b = bytearray(base)
    for j in range(i, i + n):
        b[2 * j] &= 127
        b[2 * j + 1] &= 127
        if aim == "usb" and j % 2 == 0:
            b[2 * j] |= 132
            b[2 * j + 1] |= 128
    return b


def connect(c, t):
    b = wait(c)
    return b[: 2 * t] + selected[2 * 9855 :]


def test(c):
    b = wait(c)
    r = next(rows(run(b[: 2 * 10047], False)))
    if r[16] != 501:
        return
    a = list(rows(run(b[: 2 * 10047]).split("@ 10000 ", 1)[1]))
    t = next(r[0] for r in a if r[16] == 501)
    p = next(rows(run(connect(c, t), False)))
    return [-p[1], p[2], c, t]


if __name__ == "__main__":
    assert base == keyboard(base)
    jobs = [
        c
        for c in product(
            range(8796, 8890, 4),
            [2, 4, 6, 8, 10, 14, 18, 24, 32, 42, 62, 80],
            [".", "usb"],
        )
        if c[0] + c[1] <= 8888
    ]
    jobs.extend(
        (i, n, ".")
        for i in range(9750, 9830, 2)
        for n in (1, 4, 8, 12, 18, 24, 32)
        if i + n < 9840
    )
    jobs.append((8796, 0, "."))
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))

    Path("mesadelay.txt").write_text(compact(connect((8796, 0, "."), 10047)))
    print(len(jobs), len(out), sum(x[0] == -91 for x in out), out[:3])
    Path("mesawait-search.json").write_text(json.dumps(out) + "\n")
    v = connect(*out[0][2:])
    assert v == keyboard(v) and next(rows(run(v, False)))[1:3] == [91, out[0][1]]
    Path("mesawait.txt").write_text(compact(v))
