import json
import random
import sys
import time
from concurrent.futures import ThreadPoolExecutor

from side import Path, compact, encode, prefix, rows, run


def trial(case):
    delay, first, turn, period, second, end = case
    s = f"lf4 f{delay} rf{first} lf{turn} f{period - first - turn} rf{second} lf2 f{end} df150 .220"
    b = prefix + encode(s)
    r = next(rows(run(b, False)))
    return r[1], r[2], r[7], r[15], s


def search(n, limit, seed):
    p = Path(f".local/alternate-{seed}.json")
    state = (
        json.loads(p.read_text())
        if p.exists()
        else {"done": 0, "best": None, "wins": 0}
    )
    g = random.Random(seed)
    start = time.monotonic()
    with ThreadPoolExecutor(6) as pool:
        for i in range(n):
            case = (
                g.randrange(44, 64, 2),
                g.randrange(12, 26, 2),
                g.randint(1, 3),
                g.randrange(50, 72, 2),
                g.randrange(10, 30, 2),
                g.randint(10, 60),
            )
            if i < state["done"]:
                continue
            if i == state["done"]:
                batch = []
            batch.append(case)
            if len(batch) < 48 and i < n - 1:
                continue
            for m, t, h, hp, s in pool.map(trial, batch):
                state["wins"] += int(m == 91)
                rank = [0, t, -h, s] if m == 91 else [1, hp, -t, s]
                if state["best"] is None or rank < state["best"]:
                    state["best"] = rank
                    if m == 91:
                        b = prefix + encode(s)
                        end = next(r[0] for r in rows(run(b)) if r[1] == 91)
                        Path(f".local/alternate{t}").write_text(compact(b[: 2 * end]))
            state["done"] = i + 1
            tmp = p.with_suffix(".tmp")
            tmp.write_text(json.dumps(state))
            tmp.replace(p)
            if time.monotonic() - start >= limit:
                break
    if state["best"] and state["best"][0] == 1:
        Path(f".local/finishlow-{seed}").write_text(
            compact(prefix + encode(state["best"][-1]))
        )
    print(state)


if __name__ == "__main__":
    search(*map(int, sys.argv[1:]))
