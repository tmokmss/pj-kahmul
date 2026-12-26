import os

from driftpass import to_press
from exitwall import wall
from ordercheck import (
    Path,
    ThreadPoolExecutor,
    adjust,
    carry,
    counted,
    encode,
    folder,
    json,
    keyboard,
    menu,
    product,
    replay,
    rows,
    run,
)

best = encode(Path("coverend.txt").read_text())
new = encode(Path("exitend.txt").read_text())


def compare(s, versions=(best, new)):
    fixed = [next(rows(run(v, False, seed=s)))[:17] for v in versions]
    r = carry(s)
    state = r[4][0]
    result = [s, fixed, state]
    if state[1] != 82 or not r[4][2]:
        return result
    v = to_press(r)[: 2 * state[0]]
    for z in versions:
        w = v + z[2 * 8307 :]
        assert keyboard(w) == w
        a = list(rows(run(w, seed=s)))
        assert a[state[0]][:15] == state
        result.append(
            [
                next((p[:17] for p in a if p[1] == 82 and p[3] <= 420 * 512), None),
                next((p[:17] for p in a if p[1] == 82 and p[16] == 101), None),
                a[-1][:17],
            ]
        )
    return result


def nearby(q):
    t, f, b = q
    v = bytearray(new)
    for i in range(11089, 11096):
        v[2 * i : 2 * i + 2] = bytes([72, 64]) if t <= i < t + 2 else bytes([1, 0])
    for i in range(11119, 11124):
        v[2 * i : 2 * i + 2] = bytes([193, 192]) if i == f else bytes([65, 64])
    for i in range(12379, 12384):
        v[2 * i : 2 * i + 2] = (
            bytes([65, 64]) if i >= b else bytes([best[2 * (i + 3)] & 63, 0])
        )
    if q == (11091, 11121, 12381):
        assert v == new
    assert keyboard(v) == v
    return [q, next(rows(run(v, False)))[:17]]


if __name__ == "__main__":
    assert new == wall((56, 3, 0, 12384))
    a = list(rows(run(new)))
    b = replay(menu(adjust(new)), (folder / "door.dat").read_bytes())
    assert counted(a) == counted(b) and b[-1][1:3] == [91, 5770]
    print(b[-1][:17], flush=True)
    os.environ["HAZARDS"] = "1"
    nearby((11091, 11121, 12381))
    with ThreadPoolExecutor(4) as pool:
        window = list(
            pool.map(
                nearby,
                product(range(11089, 11094), range(11119, 11124), range(12379, 12384)),
            )
        )
        seeds = list(pool.map(compare, range(373001, 373065)))
    Path("exitcheck.json").write_text(
        json.dumps(
            {"window": window, "seeds": seeds, "story": b[-1][:17]},
            separators=(",", ":"),
        )
        + "\n"
    )
