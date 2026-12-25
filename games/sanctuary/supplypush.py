import json
import os
from pathlib import Path

from keymap import keyboard
from run import encode, rows, run
from select_run import compact
from snakesupply import base, burst


def approach():
    w = burst((850, 1, 1550, 1850, 1730, 30))
    for i in (4680, 4732):
        w[2 * i + 1] |= 1
    for i in (4705, 4733):
        w[2 * i + 1] |= 2
    j, h, t = 4820, 15, 4834
    for i in range(4819, 4871):
        w[i * 2] &= 63
        w[i * 2 + 1] &= 63
        if i < j or j + h <= i < j + h + 4:
            w[i * 2] |= 64
            w[i * 2 + 1] |= 64
    w[t * 2] |= 128
    w[t * 2 + 1] |= 128
    return w


def route(t):
    w = approach()
    w[2 * 4860 : 2 * 4900] = keyboard(encode(f"l{t - 4863} lj3 ls l{4899 - t}"))
    w[2 * 4900 + 1] |= 2
    return w


def launch(c):
    t, j, h, n = c
    w = route(t)[: 2 * j - 2] + encode("l") + keyboard(encode(f"lj{h} l lj100"))
    for i in range(j + 2, j + h + 101):
        if i == j + 2:
            w[i * 2 + 1] |= 2
        if i >= j + n and not (i - j - n) % 4:
            w[i * 2] |= 128
            w[i * 2 + 1] |= 128
    return w


def align(c):
    w = launch(c)
    a = list(rows(run(w)))
    i = next(r[0] for r in a[5200:] if "Running(901," in r[-1])
    return w[: 2 * i] + base[10500:], i + 325


def hold(c):
    s, t = align((4874, 5220, 31, 26))

    j, a, b, p, d = c
    seq = f"lq lj{j} l{a} lj{b} l{d} lj52"
    v = bytearray(keyboard(encode(seq)))
    for i in range(p, len(v) // 2, 2):
        v[2 * i] |= 128
        v[2 * i + 1] |= 128
    return s[: 2 * t] + v


def fly(c):
    lead = hold((1, 3, 22, 17, 9)) + keyboard(encode("lf50 lp lf300"))

    a, b, d, j, h = c
    return lead[: a * 2] + keyboard(
        encode(f"ljf{b} lf lujf{d} lf{j} ljf{h} lf ljf50 lf160")
    )


def audit(v, seed):
    a = list(rows(run(v, seed=seed)))
    events = {}
    for r in a:
        if r[1] != 82:
            continue
        for n in r[-1].split("|"):
            if (
                n.startswith(
                    ("322,864,184,", "322,672,200,", "322,368,184,", "322,336,184,")
                )
                and int(n.split(",")[4]) == 2
            ):
                events.setdefault(n.split(",")[1], r[2])
    return {
        "bombs": events,
        "end": a[-1][:17],
        "shots": [a[i][:15] for i in (4733, 4835, 4875) if i < len(a)],
    }


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    v = fly((5785, 8, 10, 65, 26))[: 6079 * 2]
    assert keyboard(v) == v
    Path("needle.txt").write_text(compact(v))
    assert encode(Path("needle.txt").read_text()) == v
    control = bytearray(v)
    control[9465] &= 254
    control[9467] &= 253
    data = {
        seed: [audit(w, seed) for w in (v, control)]
        for seed in [12345, *range(222001, 222033)]
    }
    print(data[12345])
    Path("supplypush.json").write_text(json.dumps(data) + "\n")
    window = []
    for i in range(4829, 4840):
        for j in range(4869, 4880):
            w = bytearray(v[:9860])
            for t in (4834, 4874):
                w[2 * t] &= 127
                w[2 * t + 1] &= 127
            for t in (i, j):
                w[2 * t] |= 128
                w[2 * t + 1] |= 128
            r = next(rows(run(w, False)))
            bomb = next(n for n in r[-1].split("|") if n.startswith("322,672,200,"))
            window.append([i, j, int(bomb.split(",")[3])])
    Path("needlewindow.json").write_text(json.dumps(window) + "\n")
    print([x for x in window if x[2] <= 968])
    from concurrent.futures import ThreadPoolExecutor

    def check(seed):
        r = next(rows(run(v[:9860], False, seed=seed)))
        bomb = next((n for n in r[-1].split("|") if n.startswith("322,672,200,")), None)
        return seed, r[:9], int(bomb.split(",")[3]) if bomb else None

    with ThreadPoolExecutor(4) as pool:
        unseen = list(pool.map(check, range(223001, 223513)))
    Path("needleseeds.json").write_text(json.dumps(unseen) + "\n")
