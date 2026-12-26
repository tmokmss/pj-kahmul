import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from keymap import keyboard
from run import encode, rows, run
from select_run import compact

base = encode(Path("rocksplice.txt").read_text())


def drop(q):
    g, j, h = q
    z = bytearray(base)
    for i in range(6329, 6344):
        z[i * 2] = (z[i * 2] & 252) | (
            2 if i < 6329 + j else 1 if i < 6329 + j + h else 0
        )
    return bytes(z[: 2 * (6101 - g)] + z[2 * 6101 :])


def dive(q):
    n, g, j, h = q
    v = drop((g, j, h))
    return v[: 2 * 6085] + (v[2 * 6083 : 2 * 6085] * 4)[: 2 * n] + v[2 * 6085 :]


def fly(q):
    t, n, g, j, f = q
    z = bytearray(dive((n, g, j, 14 - j)))
    z = (
        z[: 2 * 5863]
        + bytearray(encode("r") * t)
        + z[2 * 6082 : 2 * (6086 + n)]
        + bytearray(encode("rjo") * (3 - t))
        + z[2 * (6086 + n) :]
    )
    for i in range(5863 + t, 5882 + n - g):
        for k in (0, 1):
            z[2 * i + k] = (z[2 * i + k] & 127) | 128 * (f and i % f == 0)
    return bytes(z)


def shoot(q, brake=8):
    n, g, t, s, d = q
    z = bytearray(fly((1, n, g, brake, 0)))
    z[2 * (t - 1) + 1] |= 1
    z[2 * (s + 1) + 1] |= 2
    for i in range(t, s + 1):
        if (i - t) % d == 0:
            z[2 * i] |= 128
            z[2 * i + 1] |= 128
    return bytes(z)


def guard(q):
    return shoot(q, 0)


def test(q):
    v = build(q)
    if build in (guard, shoot):
        r = next(rows(run(v[: 2 * 6123], False)))
        if r[7] != 40 or r[4] < 185 * 512:
            return
    end = 6820 if build in (drop, dive) else 6610
    a = rows(run(v[: 2 * end]).split("@ 6100 ", 1)[1])
    r = next((r for r in a if r[1] == 82), None)
    if r and r[2] < 1579 and r[7] == 40:
        z = v[: 2 * r[0]] + base[2 * 6814 :]
        assert keyboard(z) == z
        b = next(rows(run(z, False)))
        return [-b[1], b[2], q, r[:15], b[:15]]


if __name__ == "__main__":
    for name, build, jobs in [
        (
            "shaftbrake",
            drop,
            [
                (g, j, h)
                for g, j, h in product(range(1, 14), range(16), range(16))
                if j + h <= 15
            ],
        ),
        (
            "shaftheight",
            dive,
            [
                (n, g, j, h)
                for n, g, j, h in product(
                    range(1, 9), range(1, 15), range(0, 16, 2), [0, 6, 12, 15]
                )
                if j + h <= 15 and g > n
            ],
        ),
        (
            "shaftlaunch",
            fly,
            list(
                product([1, 2, 3], range(4), range(1, 8), [0, 4, 8, 12], [0, 2, 3, 4])
            ),
        ),
        (
            "shaftguard",
            guard,
            [
                (n, g, t, s, d)
                for (n, g), t, s, d in product(
                    [(1, 3), (2, 5), (2, 4), (3, 6)],
                    range(5840, 5875),
                    range(5872, 5882, 2),
                    [2, 3, 4],
                )
                if t < s
            ],
        ),
        (
            "shaftcross",
            shoot,
            [
                (n, g, t, s, d)
                for (n, g), t, s, d in product(
                    [(1, 3), (2, 5), (3, 6)],
                    range(5840, 5875),
                    range(5872, 5882, 2),
                    [2, 3, 4],
                )
                if t < s
            ],
        ),
    ]:
        with ThreadPoolExecutor(5) as pool:
            out = sorted(filter(None, pool.map(test, jobs)))
        print(
            name,
            len(jobs),
            len(out),
            sum(r[0] == -91 for r in out),
            out[:1],
            flush=True,
        )
        Path(name + "-search.json").write_text(json.dumps(out) + "\n")
        if out and out[0][0] == -91:
            _, _, q, r, _ = out[0]
            Path(name + ".txt").write_text(
                compact(build(q)[: 2 * r[0]] + base[2 * 6814 :])
            )
