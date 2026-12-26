from pulseaim import Path, ThreadPoolExecutor, aim, compact, json, keyboard, rows, run

src = aim((14885, 128))


def tweak(q):
    i, d = q
    z = bytearray(src)
    if d < 256:
        z[2 * i] = (z[2 * i] & 115) | d
        z[2 * i + 1] = (z[2 * i + 1] & 127) | (d & 128)
    else:
        z[2 * i] ^= d - 256
        z[2 * i + 1] ^= d & 64
    assert keyboard(z) == z
    return bytes(z)


def test(q):
    z = tweak(q)
    r = next(rows(run(z[: 2 * 14914], False)))
    eyes = [int(v.split(",")[3]) for v in r[-1].split("|") if v.startswith("342,")]
    if r[16] != 400:
        return
    e = next(rows(run(z, False)))
    return [-e[1], e[2], q, r[:17], eyes, e[:17]]


if __name__ == "__main__":
    jobs = [
        (i, d)
        for i in range(14725, 14914)
        for d in [0, 128, 132, 136, 320, 257, 258]
        if src[2 * i] & 140 != d
        and not (d == 257 and src[2 * i] & 2 or d == 258 and src[2 * i] & 1)
    ]
    with ThreadPoolExecutor(4) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] == -91 for r in out), out[:1])
    Path("pulseduo-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91:
        Path("pulseduo.txt").write_text(compact(tweak(out[0][2])))
