import os

from ninefinishcheck import (
    adjust,
    carry,
    counted,
    data,
    encode,
    folder,
    menu,
    replay,
    trial,
)
from walkjump import finish, jump
from walkpair import (
    Path,
    ThreadPoolExecutor,
    capsule,
    json,
    keyboard,
    product,
    rows,
    run,
)

pair = encode(Path("pairfinish.txt").read_text())


def compare(s):
    fixed = []
    for v, k in [(finish, 3740), (pair, 3738)]:
        a = list(rows(run(v, seed=s)))
        fixed.append([a[k - 2196][:15], a[k][:15], a[-1][:15]])
    r = carry(s)
    out = [s, fixed, r[4][0], r[4][2]]
    if not r[4][2]:
        return out
    _, v, a = trial(r, data["search"][0])
    for w, k in [(finish, 3740), (pair, 3738)]:
        keys = w[: 2 * k] + v[4472:]
        assert keyboard(keys) == keys
        b = list(rows(run(keys, seed=s)))
        out.append([next((p[:17] for p in b if p[1] == 87), None), b[-1][:17]])
    return out


def nearby(q):
    turn, start, shot = q
    v = jump((turn, start, 4, 0)) + capsule((shot, 0))[1606:]
    assert keyboard(v) == v
    a = list(rows(run(v)))
    return [q, a[1542 + start - 774][:15], a[-1][:15]]


if __name__ == "__main__":
    assert keyboard(pair) == pair == capsule((2, 0))
    a = list(rows(run(pair)))
    b = replay(menu(adjust(pair)), (folder / "door.dat").read_bytes())
    assert counted(a) == counted(b) and b[-1][1:3] == [91, 5781]
    print(b[-1][:17], flush=True)
    known = encode(Path("flareup.txt").read_text())[4472:]
    ref = []
    for v, k in [(finish, 3740), (pair, 3738)]:
        w = v[: 2 * k] + known
        assert keyboard(w) == w
        ref.append(next(rows(run(w, False, seed=329030)))[:17])
    print(ref, flush=True)
    os.environ["HAZARDS"] = "1"
    with ThreadPoolExecutor(4) as pool:
        window = list(
            pool.map(nearby, product(range(767, 772), range(772, 777), range(5)))
        )
        print([p[0] for p in window if p[-1][1] == 91], flush=True)
        out = list(pool.map(compare, range(356001, 356065)))
    print(
        {p[-1][1] for t in out for p in t[1]},
        sum(t[2][1] == 82 for t in out),
        sum(len(t) == 6 for t in out),
    )
    Path("pairfinishcheck.json").write_text(
        json.dumps({"story": b[-1][:17], "known": ref, "window": window, "seeds": out})
        + "\n"
    )
