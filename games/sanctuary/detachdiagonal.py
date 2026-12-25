from detachstair import (
    Path,
    ThreadPoolExecutor,
    compact,
    encode,
    json,
    keyboard,
    product,
    rows,
    run,
    step,
    w,
)


def route(c):
    x, n, g, u, h = c
    return (
        step((0, 250, 3, 72))[:1146]
        + encode("r") * x
        + keyboard(encode(f"rj{n} r{g} uj{u} r{h} rj24"))
    )


def test(c):
    b = route(c)
    p = next(rows(run(b, False)))
    if p[2] > 192 or p[7] != 50 or p[3] < 184 * 512:
        return
    a = next((r for r in rows(run(b)) if r[-1].startswith("Running(900")), None)
    if a:
        return [a[2], a[3], a[4], a[5], a[6], a[0], c]


def finish(a):
    b = route(a[-1])[: 2 * a[5]] + w[904:]
    p = next(rows(run(b, False)))
    if p[1] == 91:
        return [p[2], a]


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as pool:
        out = sorted(
            filter(
                None,
                pool.map(
                    test,
                    product(
                        range(3), range(20, 28), range(1, 4), range(13, 18), range(1, 4)
                    ),
                ),
            )
        )
        print(len(out), out[:2], flush=True)
        unique = {}
        for x in out:
            unique.setdefault(tuple(x[1:5]), x)
        wins = sorted(filter(None, pool.map(finish, unique.values())))
    print(len(wins), wins[:2])
    Path("detachdiagonal-search.json").write_text(
        json.dumps({"found": out, "wins": wins}) + "\n"
    )
    if wins:
        a = wins[0][1]
        Path("detachdiagonal.txt").write_text(
            compact(route(a[-1])[: 2 * a[5]] + w[904:])
        )
