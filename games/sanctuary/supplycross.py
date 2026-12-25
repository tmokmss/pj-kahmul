import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from adaptive import cross, live
from keymap import keyboard
from run import encode, rows, run
from select_run import compact
from snakesupply import base, split


def trial(seed):
    v = split(850)
    v[3101] |= 1
    s, r = live(compact(v[:3102]), cross, 2300, seed)
    keys = keyboard(encode(s))
    assert next(rows(run(keys, False, seed=seed)))[:15] == r[:15]
    report = {"seed": seed, "arrival": r[:15], "actions": compact(keys[3102:])}
    fixed = encode(Path("splitxp.txt").read_text())
    report["fixed"] = next(
        (x[:15] for x in rows(run(fixed[:7702], seed=seed)) if x[1] == 82), None
    )
    if r[1] == 82:
        suffix = bytearray(base[6354:6872])
        suffix[71] |= 2
        a = list(rows(run(keys + suffix, seed=seed)))
        report["snake"] = a[r[0] + 48][:15]
        report["missile"] = a[-1][:15]
    return report


if __name__ == "__main__":
    with ThreadPoolExecutor(4) as pool:
        data = list(pool.map(trial, [12345, *range(221001, 221033)]))
    Path("supplycross.json").write_text(json.dumps(data) + "\n")
    for r in data:
        print(
            r["seed"],
            r["arrival"][:3],
            r.get("snake", [])[11:13],
            r.get("missile", [])[11:13],
        )
