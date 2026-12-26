from lipcheck import (
    Path,
    ThreadPoolExecutor,
    json,
    rows,
    run,
    winner,
)
from shaftlip import keyboard, product


def dive(q):
    f, b, left, back = q
    w = bytearray(
        winner[: 2 * 778] + bytes([98, 80, 128, 128]) + winner[2 * 780 : 2 * 783]
    )
    for i in range(783, 800):
        d = 2 if i <= b else 1
        j = 64 * int(i in (b, left, back))
        x = 128 * int(i == f)
        w += bytes([d | j | x, j | x])
    w += winner[2 * 800 :]
    assert keyboard(w) == w
    return bytes(w)


def test(q):
    v = dive(q)
    r = next(rows(run(v[: 2 * 823], False)))
    if not r[7] or r[11:14] != [10, 2, 1] or r[4] < 245000:
        return
    z = next(rows(run(v[: 2 * 1548], False)))
    return [q, r[:15], z[:15]]


if __name__ == "__main__":
    jobs = [
        q
        for q in product(
            range(785, 795), range(789, 796), range(793, 799), range(794, 800)
        )
        if q[2] > q[1] + 1 and q[3] >= q[2] and q[3] < 799
    ]
    with ThreadPoolExecutor(5) as pool:
        out = list(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[-1][13] == 41 for r in out), out[:1])
    Path("lipdive.json").write_text(json.dumps(out) + "\n")
