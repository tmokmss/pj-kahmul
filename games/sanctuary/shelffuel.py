import os

from ledgeadapt import (
    Path,
    ThreadPoolExecutor,
    crossing,
    encode,
    fast,
    json,
    keyboard,
    re,
    rows,
    run,
    unpack,
)


def enter(p, mode):
    w = bytearray(fast[2 * 8303 :])
    if mode == 2 and p[7] < 40:
        i = next(
            k
            for limit, k in ((10, 9245), (22, 9390), (27, 9760), (39, 9930))
            if p[7] <= limit
        )
        k = 2 * (i - 8303)
        w[k] |= 32
        w[k + 1] |= 16
        w[k + 2 : 2 * (10512 - 8303)] = (
            fast[2 * 10296 : 2 * 10512] + fast[2 * (i + 1) : 2 * 10295] + encode("l")
        )
    if mode and p[8] < 9:
        w[68:84] = encode("l2 ljo l ljo8")
    return bytes(w)


def investigate(seed):
    _, w, p = crossing(seed, 112, fast, ref, buttons)
    if p[1] != 82:
        return [seed, p[:15], []]
    results = []
    for mode in range(3) if seed < 386001 else (2, 3):
        v = w + enter(p, min(mode, 2))
        if mode == 3:
            mark = results[-1][4][1]
            i = mark[0] if mark else 0
            delay = max(0, (72319 - mark[4] + 767) // 1535) if mark else 0
            if delay:
                v = (
                    v[: 2 * i]
                    + (keyboard(encode("ds d")) * ((delay + 1) // 2))[: 2 * delay]
                    + v[2 * i :]
                )
        assert keyboard(v) == v
        a = list(rows(run(v, seed=seed)))[p[0] :]
        assert a[0][:15] == p[:15]
        gates = [
            next(
                (r[2] - p[2] for r in a if re.search(rf"\|322,{x},\d+,\d+,2\b", r[-1])),
                None,
            )
            for x in (1648, 1792, 1584, 864, 672, 368, 336)
        ]
        m = next((r[:15] for r in a if r[11] == 10), None)
        h = next((r[:15] for r in a if r[7] == 50), None)
        marks = [
            next(
                (
                    r[:15]
                    for r in a
                    if r[2] == p[2] + tick + 4 * int(mode > 0 and p[8] < 9)
                ),
                None,
            )
            for tick in (450, 505, 539, 950)
        ]
        results.append([gates, a[-1][:17], m, h, marks])
    return [seed, p[:15], results]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    ref = list(rows(run(fast)))
    buttons = unpack(fast)
    with ThreadPoolExecutor(4) as pool:
        for first, name in [
            (384001, "shelffuel"),
            (385001, "shelfstate"),
            (386001, "shelfdelay"),
        ]:
            out = list(pool.map(investigate, range(first, first + 64)))
            ok = [r for _, _, r in out if r]
            print(
                first,
                len(ok),
                [
                    [sum(bool(r[i][0][j]) for r in ok) for j in range(7)]
                    for i in range(len(ok[0]))
                ],
                flush=True,
            )
            if first == 384001:
                out = [[s, p, [t[:2] for t in r]] for s, p, r in out]
            Path(name + ".json").write_text(json.dumps(out) + "\n")
