"""接触時刻と残りHPを独立に変えて、ダメージと回復を分離する。"""

import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from adaptive import unpack
from invariant_heart import inspect, keys
from run import encode, rows, run
from select_run import compact

results = {}
for jump in [None, 3254, 3255, 3256, 3257]:
    for heal in [False, True]:
        trial = bytearray(keys[: 3262 * 2])
        if jump:
            at = slice(2 * jump, 2 * jump + 2)
            trial[at] = encode(unpack(trial[at])[0] + "jo")
        if heal:
            at = slice(2 * 3230, 2 * 3231)
            trial[at] = encode(unpack(trial[at])[0] + "ik . d l . jo .126 jo .65 ik")
        trace = list(rows(run(bytes(trial), seed=881876)))
        if jump == 3255 and not heal:
            Path("invariant_jump.txt").write_text(compact(trial[: 2 * trace[-1][0]]))
        results[f"jump={jump},heal={heal}"] = [
            [r[0], r[2], r[3], r[4], r[7], r[9], r[25].split(" |")[0]]
            for r in trace
            if 2309 <= r[2] <= 2313
        ][:5]
        if jump in (3255, None):
            if heal:
                assert trace[-1][7] == 47
            else:
                assert trace[-1][7] == (0 if jump else 2)

with ThreadPoolExecutor(3) as pool:
    checks = list(pool.map(inspect, range(910001, 910129)))
results["seeds_910001_910128"] = {
    "zero_hp": checks.count(1),
    "positive_hp_death": [x for x in checks if isinstance(x, list)],
}
Path("invariant_collision.json").write_text(json.dumps(results, indent=2) + "\n")
