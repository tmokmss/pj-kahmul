from arcstore import Path, compact, rows, run, store


def passage(i, h):
    return store((6170, (4, 6064, 5, 6115), i, h, 0))


if __name__ == "__main__":
    v = passage(7440, 1)
    n = next(p[0] for p in rows(run(v)) if p[1] == 91)
    Path("arcpass.txt").write_text(compact(v[: 2 * n]))
