from fastfinish import Path, compact, end, rows, run


def route(i):
    return end((0, 0, 0, 0), i, 12)


if __name__ == "__main__":
    out = []
    for i in range(6663, 6673):
        b = route(i)
        r = next(rows(run(b, False)))
        if r[1] == 91:
            out.append((r[2], i))
    print(out)
    b = route(min(out)[1])
    t = next(r[0] for r in rows(run(b)) if r[1] == 91)
    Path("earlyturn.txt").write_text(compact(b[: 2 * t]))
