from pathlib import Path

from relaysnake import compact, keyboard, rows, run, snake


def wait(t):
    w = snake((0, 5950, 12))
    return w[: 2 * 6220] + bytes(t * 2) + w[2 * 6220 :]


if __name__ == "__main__":
    w = wait(1)
    assert keyboard(w) == w
    n = next(r[0] for r in rows(run(w)) if r[1] == 91)
    Path("relaywait.txt").write_text(compact(w[: 2 * n]))
