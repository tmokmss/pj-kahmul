from driftbrakecheck import fast
from driftcarry import (
    Path,
    ThreadPoolExecutor,
    approach,
    crossing,
    json,
    os,
    retry,
    rows,
    run,
)
from driftpair import encode, keyboard
from ridgefall import slide


def to_press(r):
    s, starts, _, _, (state, _, _) = r
    d, v = crossing((s, 0, 11))
    z = v
    if d[2] != state:
        for k in starts:
            z, b = retry(s, v, k)
            if b[-1][:15] == state:
                break
        assert b[-1][:15] == state
    _, inputs = approach(s, [s, None, state], z)
    return inputs[2] + keyboard(encode("uf460"))


def test(r):
    s, press = r[0], r[4][2]
    w = to_press(r)
    a = list(rows(run(w, seed=s)))
    assert a[press[0]][:19] == press
    end = next((p for p in a[press[0] :] if p[15] == 0), None)
    if end is None:
        return [s, a[-1][:19]]
    return to_ballos(s, w, end)[0]


def to_ballos(s, w, end):
    i = end[0] + 1
    v = slide(w[: 2 * i] + fast[2 * 11170 :], i, (73, 112, 129))
    a = list(rows(run(v, seed=s)))
    stage = next((p for p in a if p[1] == 85), None)
    if stage is None:
        return [s, end[:19], a[-1][:19]], v, a
    v = v[: 2 * stage[0]] + fast[2 * 11386 :]
    assert keyboard(v) == v
    a = list(rows(run(v, seed=s)))
    ballos = next((p[:19] for p in a if p[1] == 87), None)
    return [s, end[:19], stage[:19], ballos, a[-1][:19]], v, a


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = [r for r in json.loads(Path("driftcarry.json").read_text()) if r[4][2]]
    with ThreadPoolExecutor(4) as pool:
        out = list(pool.map(test, jobs))
    print(
        len(out),
        sum(len(r) >= 3 for r in out),
        sum(len(r) == 5 and bool(r[3]) for r in out),
    )
    Path("driftpass.json").write_text(json.dumps(out) + "\n")
