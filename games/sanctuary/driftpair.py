from driftretry import (
    Path,
    ThreadPoolExecutor,
    compact,
    cross,
    crossing,
    encode,
    json,
    keyboard,
    live,
    os,
    retry,
    rows,
    run,
    switches,
    unpack,
)


def control(s, v, k):
    def choose(r, actions):
        if r[1] != 81:
            return
        return unpack(keyboard(encode(cross(r, actions))))[0]

    keys, end = live(compact(v[: 2 * k]), choose, 3900, s)
    z = encode(keys)
    a = list(rows(run(z, seed=s)))
    assert keyboard(z) == z and a[-1][:15] == end[:15]
    return z, a


def trial(s):
    d, v = crossing((s, 0, 11))
    a = list(rows(run(v, seed=s)))
    record = [s, d[2]]
    for k, hit, x in switches(a, v):
        row = [k, hit, x]
        for method in (control, retry):
            _w, b = method(s, v, k)
            at = next((r for r in b[k:] if r[2] == a[k + 2][2]), None)
            row.append(
                [
                    at[21] if at else None,
                    at is not None and f"|279,{x}," in at[-1],
                    b[-1][:15],
                ]
            )
        record.append(row)
    return record


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    with ThreadPoolExecutor(4) as pool:
        out = list(pool.map(trial, range(328001, 328065)))
    print(len(out), sum(len(r) - 2 for r in out))
    Path("driftpair.json").write_text(json.dumps(out) + "\n")
