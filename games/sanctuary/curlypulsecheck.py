import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from curlypulse import fast, route, rows, run
from flarecheck import adjust, counted, folder, menu, replay
from run import encode

new = route([4] * 7, 1)


def trial(s):
    records = []
    for v, i in [(fast, 2236), (new, 3740)]:
        entry = next(rows(run(v[: 2 * i], False, seed=s)))
        end = next(rows(run(v, False, seed=s)))
        records.append([entry[:15], end[:15]])
    return records


if __name__ == "__main__":
    assert new == encode(Path("curlypulse.txt").read_text())
    a = list(rows(run(new)))
    b = replay(menu(adjust(new)), (folder / "door.dat").read_bytes())
    assert counted(a) == counted(b) and b[-1][1:3] == [91, 5791]
    print(b[-1][:17], flush=True)
    seeds = range(349001, 349065)
    with ThreadPoolExecutor(4) as pool:
        data = dict(zip(seeds, pool.map(trial, seeds)))
    print(
        sum(
            x[0][1:3] == [81, 762] and y[0][1:3] == [81, 754] for x, y in data.values()
        ),
        {v[1][1] for p in data.values() for v in p},
    )
    Path("curlypulsecheck.json").write_text(
        json.dumps({"story": b[-1][:17], "seeds": data}) + "\n"
    )
