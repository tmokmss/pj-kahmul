from flarecenter import (
    Path,
    ThreadPoolExecutor,
    encode,
    json,
    keyboard,
    prefix,
    product,
    rows,
    run,
)
from select_run import compact


def upward(base, q):
    n, t, d = q
    v = base + keyboard(
        encode(f"uf658 luf{n} up uf{t} uq uf{d} jf20 ufjo46 uf460 f400")
    )
    return v[: len(base) + 2 * 1619] + keyboard(encode("uf200 f400"))


def test(q):
    v = upward(base, q)
    r = next(rows(run(v, False, seed=329030)))
    return [-r[1], r[15], r[2], q, r[:19]]


if __name__ == "__main__":
    base = prefix()
    with ThreadPoolExecutor(4) as pool:
        out = sorted(pool.map(test, product([47, 53], [30, 125], [1, 97])))
    print(len(out), sum(r[0] == -91 for r in out), out[:2])
    Path("flareup-search.json").write_text(json.dumps(out) + "\n")
    if out[0][0] == -91:
        v = upward(base, out[0][3])
        end = next(r[0] for r in rows(run(v, seed=329030)) if r[1] == 91)
        assert keyboard(v) == v
        Path("flareup.txt").write_text(compact(v[: 2 * end]))
