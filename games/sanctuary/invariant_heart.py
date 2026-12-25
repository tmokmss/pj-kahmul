"""接触で死亡した同一更新にハートを拾い、死亡イベント中にHPが正なら反例。"""

import json
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from run import encode, rows, run

keys = encode(Path("detach.txt").read_text())[: 3379 * 2] + encode(".200")


def inspect(seed):
    final = next(rows(run(keys, trace=False, seed=seed)))
    if final[7] > 0 and final[1] == 81:
        for row in rows(run(keys, seed=seed)):
            if row[25].startswith("Running(40, 0)") and row[7]:
                return [seed, row]
    return int(final[7] == 0)


if __name__ == "__main__":
    start = time.monotonic()
    n = 0
    deaths = 0
    found = []
    with ThreadPoolExecutor(4) as pool:
        for offset in range(0, 12288, 128):
            batch = list(pool.map(inspect, range(875001 + offset, 875129 + offset)))
            for result in batch:
                if isinstance(result, list):
                    found.append(result)
                else:
                    deaths += result
            n += len(batch)
            elapsed = round(time.monotonic() - start, 2)
            print(n, deaths, found, elapsed, flush=True)
            if found or elapsed > 90:
                break
    Path("invariant_heart.json").write_text(
        json.dumps(
            {
                "first_seed": 875001,
                "total": n,
                "deaths": deaths,
                "found": found,
                "seconds": elapsed,
            },
            indent=2,
        )
        + "\n"
    )
