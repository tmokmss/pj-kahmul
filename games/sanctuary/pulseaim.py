from pulsesync import Path, ThreadPoolExecutor, json, keyboard, rows, run, sync
from select_run import compact

base = sync((14466, 14484, 3))


def aim(q):
    i, d = q
    z = bytearray(base)
    z[2 * i] = (z[2 * i] & 115) | d
    z[2 * i + 1] = (z[2 * i + 1] & 127) | (d & 128)
    assert keyboard(z) == z
    return bytes(z)


def test(q):
    z = aim(q)
    r = next(rows(run(z[: 2 * 14914], False)))
    eyes = [int(v.split(",")[3]) for v in r[-1].split("|") if v.startswith("342,")]
    if r[16] != 400:
        return [0, sum(max(0, x - 899) for x in eyes), q, r[7], eyes]
    e = next(rows(run(z, False)))
    return [-e[1], e[2], q, r[7], eyes, e[:17]]


if __name__ == "__main__":
    jobs = [
        (i, d)
        for i in range(14484, 14914)
        for d in ([0, 128, 132, 136] if i > 14700 else [0, 128])
        if base[2 * i] & 140 != d
    ]
    with ThreadPoolExecutor(4) as pool:
        out = sorted(pool.map(test, jobs))
    print(len(out), sum(r[0] < 0 for r in out), out[:2])
    Path("pulseaim-search.json").write_text(json.dumps(out) + "\n")
    if out[0][0] == -91:
        Path("pulseaim.txt").write_text(compact(aim(out[0][2])))
