import json
import random
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from invariant_heart import keys
from run import encode, rows, run
from select_run import compact


def modify(n):
    rng = random.Random(n)
    seq = bytearray(keys[: 3379 * 2])
    for _ in range(5):
        t = rng.randint(1710, 2700)
        duration = rng.randint(7, 60)
        direction = rng.choice([".", "r", "l", "rjo", "ujo", "rjsob", "rsb", "usb"])
        seq[t * 2 : (t + duration) * 2] = encode(direction) * duration
    return bytes(seq) + encode(".180")


def inspect(n):
    trial = modify(n)
    final = next(rows(run(trial, trace=False)))
    if final[7] > 0 and final[1] == 81 and "(40," in final[25]:
        return [n, final[:15], final[25][:28]]
    return int(final[7] == 0)


if __name__ == "__main__":
    start = time.monotonic()
    deaths = 0
    count = 0
    found = []
    with ThreadPoolExecutor(4) as pool:
        for offset in range(0, 16384, 128):
            for row in pool.map(inspect, range(offset, offset + 128)):
                count += 1
                if isinstance(row, list):
                    found.append(row)
                    Path("invariant_fixed.txt").write_text(compact(modify(row[0])))
                else:
                    deaths += row
            elapsed = round(time.monotonic() - start, 2)
            print(count, deaths, found, elapsed, flush=True)
            if found or elapsed > 150:
                break
    Path("invariant_fixed.json").write_text(
        json.dumps(
            {"total": count, "deaths": deaths, "found": found, "seconds": elapsed},
            indent=2,
        )
        + "\n"
    )
