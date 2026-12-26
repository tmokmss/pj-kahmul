import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from mesafinal import adjust, counted, folder, menu, record, replay
from presscycle import change, rows, run, src
from run import encode

best = encode(Path("presscouple.txt").read_text())
pair = [(10705, 136), (10886, 136)]


def comparison(seed):
    return [next(rows(run(z, False, seed=seed)))[:15] for z in (record, best)]


if __name__ == "__main__":
    assert best == change(pair)
    t = replay(menu(adjust(best)), (folder / "door.dat").read_bytes())
    a = list(rows(run(best)))
    assert counted(t) == counted(a)
    checkpoints = []
    for z in (src, change(pair[:1]), change(pair[1:]), best):
        b = list(rows(run(z[:21970])))
        checkpoints.append(
            [next(r[:17] for r in b if r[0] == k) for k in (10705, 10886, 10913, 10985)]
        )
    with ThreadPoolExecutor(4) as pool:
        data = dict(
            zip(range(303001, 303065), pool.map(comparison, range(303001, 303065)))
        )
    print(
        t[-1][:15],
        [(c[-1][15], c[2][14]) for c in checkpoints],
        {(r[1], r[7]) for p in data.values() for r in p},
    )
    Path("presspaircheck.json").write_text(
        json.dumps({"story": t[-1][:15], "battle": checkpoints, "seeds": data}) + "\n"
    )
