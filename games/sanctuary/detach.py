import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from keymap import keyboard
from run import encode, rows, run

base = encode(Path("ledgekeep.txt").read_text())
off = keyboard(encode(". d r j s29 j s23 j .4 i"))
on = keyboard(encode(". d r j s50 j s40 j s50 j .5 i"))


def glide(i, n):
    opening = keyboard(bytes([base[2 * i] | 32, base[2 * i + 1]]))
    return base[: 2 * i] + opening + off + encode(f"r{n}") + keyboard(encode("ri")) + on


def rope(i, h, n):
    return (
        glide(i, n)
        + encode("r" + str(1176 - i - n))
        + base[2366 : 2 * (1392 + h)]
        + base[2812:]
    )


def test(t):
    w = rope(*t)
    a = list(rows(run(w[:3500])))
    entry = next((r[2] for r in a if r[1] == 81), None)
    return [t, entry, next(rows(run(w, False)))[:3] if entry else None]


def seed(s):
    out = []
    for w in (base, rope(1163, 5, 1)):
        a = list(rows(run(w[:3500], seed=s)))
        out.append(
            [
                next((r[2] for r in a if r[1] == 81), None),
                next(rows(run(w, False, seed=s)))[:3],
            ]
        )
    return out


def controls():
    out = {}
    for label, w in {
        "release": base[:3080],
        "close": base[:3078] + keyboard(encode("rji . e")),
        "detach": glide(1539, 1),
    }.items():
        a = list(
            rows(run(w + keyboard(encode("rj" if label == "detach" else "r r rj"))))
        )
        out[label] = [
            r[:9] + [r[21]]
            for r in a
            if r[2] in range(902, 906) and r[-1].startswith("Ended")
        ]
    for end in (430, 2033, 1588, 10606):
        for label, w in (("release", base[: 2 * end]), ("detach", glide(end - 1, 1))):
            a = list(
                rows(run(w + keyboard(encode("rj" if label == "detach" else "r r rj"))))
            )
            tick = a[end][2]
            out[f"{end}-{label}"] = [
                r[:9] + [r[21]]
                for r in a[end:]
                if r[2] <= tick + 3 and r[-1].startswith("Ended")
            ]
    return out


if __name__ == "__main__":
    w = rope(1163, 5, 1)
    assert w == keyboard(w) == encode(Path("detach.txt").read_text())[: len(w)]
    with ThreadPoolExecutor(5) as pool:
        results = list(
            pool.map(test, product(range(1161, 1166), range(3, 8), range(1, 6)))
        )
        seeds = {
            s: v
            for s, v in zip(
                range(233001, 233065), pool.map(seed, range(233001, 233065))
            )
        }
    data = {"controls": controls(), "timing": results, "seeds": seeds}
    Path("detach-check.json").write_text(json.dumps(data) + "\n")
    print(data["controls"])
