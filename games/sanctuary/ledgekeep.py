from ledgesync import (
    Counter,
    Path,
    ThreadPoolExecutor,
    aim,
    compact,
    json,
    rows,
    run,
    v,
)


def keep(c):
    t, land, k, delta, gap = c
    start = land + delta
    offset = start - 3476 - (t - 3482 + gap)
    return (
        aim(k)[: 2 * start]
        + v[2 * 3476 : 2 * 3650]
        + v[2 * (3650 + offset) :]
        + bytes(120)
    )


def test(c):
    p = next(rows(run(keep(c), False)))
    return -p[1], p[2], p[3], c


if __name__ == "__main__":
    candidates = json.loads(Path(".local/ledgesync").read_text())
    cases = [c for _, _, x, _, c in candidates if x < 705000]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    print(len(out), Counter(r[0] for r in out), out[:2])
    Path(".local/ledgekeep").write_text(json.dumps(out))
    if out and out[0][0] == -91:
        b = keep(out[0][-1])
        end = next(r[0] for r in rows(run(b)) if r[1] == 91)
        Path("ledgekeep.txt").write_text(compact(b[: 2 * end]))
