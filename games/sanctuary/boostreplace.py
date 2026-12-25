import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from adaptive import unpack
from keymap import keyboard
from run import encode, rows, run
from select_run import compact

v = bytearray(encode(Path("arcpass.txt").read_text()))
keys = unpack(v)


def replace(i, k):
    b = v.copy()
    if k == "menu":
        b[2 * i - 2] |= 32
        b[2 * i - 1] |= 16
        b[2 * i : 2 * i + 2] = encode(". e")
    elif k == "early":
        b[2 * i - 2] &= 191
        b[2 * i - 1] &= 191
        del b[2 * i : 2 * i + 2]
    else:
        del b[2 * i : 2 * i + 2]
    assert keyboard(b) == b
    return b


def test(i):
    results = {}
    for k in ("menu", "early", "hold"):
        b = replace(i, k)
        p = next(rows(run(b + bytes(200), False)))
        results[k] = p[:10]
        if k == "menu":
            a = list(rows(run(b[: 2 * (i + 3)])))
            results["transition"] = [q[:11] for q in a[i : i + 4]]
    return i, keys[i - 1 : i + 2], results


if __name__ == "__main__":
    data = json.loads(Path("boostexit.json").read_text())
    cases = [
        i
        for i, e, *_ in data["passage 1"]["events"]
        if e[0] == "release"
        and "j" in keys[i - 1]
        and "j" not in keys[i]
        and "j" in keys[i + 1]
    ]
    with ThreadPoolExecutor(5) as pool:
        out = list(pool.map(test, cases))
    wins = sorted(
        (r[2], i, k)
        for i, _, d in out
        for k, r in d.items()
        if k != "transition" and r[1] == 91
    )
    print(len(cases), wins)
    Path("boostreplace.json").write_text(json.dumps(out) + "\n")
    if wins and wins[0][0] < 6378:
        _, i, k = wins[0]
        b = replace(i, k) + bytes(200)
        n = next(p[0] for p in rows(run(b)) if p[1] == 91)
        Path("boostreplace.txt").write_text(compact(b[: 2 * n]))
