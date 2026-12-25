from backverify import Path, clear, new, rows, run
from select_run import compact


def early(x, y, z):
    b = clear(((6275 + x, 3, 15 + y, 6290), -4 + z))
    b[:12000] = new[:12000]
    return b


if __name__ == "__main__":
    b = early(0, 0, 0)
    t = next(r[0] for r in rows(run(b)) if r[1] == 91)
    Path("backearly.txt").write_text(compact(b[: 2 * t]))
