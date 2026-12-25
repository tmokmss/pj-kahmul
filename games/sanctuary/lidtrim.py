from lid import v as old
from lidpress import Path, ThreadPoolExecutor, compact, json, keyboard, rows, run


def build(events):
    b = old[: 2 * 6168] + old[2 * 6170 :] + bytes(100)
    for i in sorted(events, reverse=True):
        k = 2 * (i if i < 6170 else i - 2)
        for j in [k + 2, k]:
            b[j] |= 164 if i < 6170 else 160
            b[j + 1] |= 144
            b[j + 2 : j + 2] = bytes([0, 0, 0, 8])
    assert keyboard(b) == b
    return b


def trim(c):
    start, reverse = c
    events = list(range(start, start + 36, 2)) + list(range(10615, 10643, 2))
    win = 6368
    for i in sorted(events, reverse=reverse):
        b = build(set(events) - {i})
        p = next(rows(run(b, False)))
        if p[1] == 91 and p[2] <= win:
            win = p[2]
            events.remove(i)
    return win, len(events), events


if __name__ == "__main__":
    with ThreadPoolExecutor(4) as pool:
        out = sorted(
            pool.map(trim, [(i, d) for i in [6022, 6026] for d in [False, True]])
        )
    print(out)
    Path("lidtrim-cases.json").write_text(json.dumps(out) + "\n")
    b = build(out[0][-1])
    end = next(p[0] for p in rows(run(b)) if p[1] == 91)
    Path("lidtrim.txt").write_text(compact(b[: 2 * end]))
