"""武器選択と使用アイテム、被弾時と経験値減算時の武器の一致を調べる。"""

import hashlib
import json
import time
from pathlib import Path
from profile import build

from run import encode, root, rows, run
from select_run import compact


def replay(keys, seed=12345, fast=True):
    output = run(keys, seed=seed, fast=fast)
    trace = list(rows(output))
    assert len(trace) == len(keys) // 2 + 1
    return trace, hashlib.sha256(output.encode()).hexdigest()


def sample(trace):
    return [
        [i, t[7], t[9], *t[11:15], t[25].split(" |")[0]]
        for i, t in enumerate(trace)
        if i in (1829, 1830, 1851, 1852, 1978, 1980, 2044, 2045, 2052, 2053, 2054)
    ]


def main():
    assert (root.parents[1] / "user/Profile.dat").read_bytes() == build("G")
    source = encode(Path("detach.txt").read_text())
    start = time.monotonic()
    results = {}
    keys = source[: 1829 * 2] + encode(
        "rjsoibk .6 d .6 l .7 djo .126 jo .65 l .6 ik . q ."
    )
    Path("invariant_menu.txt").write_text(compact(keys))
    baseline, digest = replay(keys)
    assert baseline[1829][7] == 50 and baseline[1830][7] == 45
    assert baseline[2045][11:15] == [10, 2, 41, 28]
    assert baseline[2053][7] == 50 and baseline[2053][13] == 36
    results["columns"] = [
        "update",
        "hp",
        "shock",
        "weapon",
        "level",
        "xp",
        "ammo",
        "script",
    ]
    results["samples"] = {"simultaneous": sample(baseline)}
    results["trace_sha256"] = [digest, replay(keys)[1], replay(keys)[1]]
    assert len(set(results["trace_sha256"])) == 1

    for name, change in {
        "no_down": ". jo .",
        "no_ok": ". d .",
        "up_only": ". u .",
        "up_ok": ". ujo .",
        "down_early": "d jo .",
        "down_late": ". jo d",
        "ok_early": "jo d .",
        "ok_late": ". d jo",
    }.items():
        control = keys[: 1850 * 2] + encode(change) + keys[1853 * 2 :]
        if name == "no_down":
            Path("invariant_control.txt").write_text(compact(control))
        trial, _ = replay(control)
        results["samples"][name] = sample(trial)
        results.setdefault("first_trace_difference", {})[name] = next(
            (i for i, (a, b) in enumerate(zip(baseline, trial)) if a != b), None
        )

    for delay in [-2, -1, 0, 1, 2]:
        n = 2 * (1829 + delay)
        control = (
            source[:n]
            + bytes(a | b for a, b in zip(source[n : n + 2], encode("ik")))
            + keys[1830 * 2 :]
        )
        trial, _ = replay(control)
        results.setdefault("menu_offset", {})[delay] = [
            [r[0], r[7], r[11], r[13]]
            for r in [trial[1830 + delay], trial[2045 + delay], trial[2053 + delay]]
        ]

    for seed in range(874501, 874533):
        trial, _ = replay(keys, seed)
        ref, _ = replay(encode(Path("invariant_control.txt").read_text()), seed)
        assert trial[2045][11] == 10 and ref[2045][11] == 1
        assert trial[2045][7] == ref[2045][7] == 50
        assert trial[2053][11] == ref[2054][11] == 10
        results.setdefault("fresh_seeds", {})[seed] = [
            trial[1829][7],
            trial[1830][7],
            trial[2045][13],
            trial[2053][13],
            ref[2054][13],
        ]
    results["fast_seconds"] = round(time.monotonic() - start, 3)
    normal, results["normal_trace_sha256"] = replay(keys, fast=False)
    assert normal == baseline
    results["total_seconds"] = round(time.monotonic() - start, 3)
    Path("invariant_menu.json").write_text(json.dumps(results, indent=2) + "\n")


if __name__ == "__main__":
    main()
