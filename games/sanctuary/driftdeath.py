import os

from adaptive import live
from driftretry import compact, crossing, detach, encode, rows, run

if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    seed = 338045
    _, v = crossing((seed, 0, 11))
    w = detach(v, 3990)[: 2 * 4209]
    for data in (w[:8000], w):
        expected = list(rows(run(data, seed=seed)))[-1]
        keys, r = live(compact(data), lambda *_: None, 0, seed)
        assert r[:15] == expected[:15]
        assert encode(keys) == data[: 2 * r[0]]
        print(len(data) // 2, r[:8])
