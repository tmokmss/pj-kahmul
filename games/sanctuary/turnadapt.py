import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from ledgeadapt import fast, rows, run, trial, unpack
from turnearly import winner


def compare(seed):
    return trial(seed, 112, paths)


if __name__ == "__main__":
    with ThreadPoolExecutor(4) as pool:
        paths = [(fast, list(rows(run(fast))), unpack(fast))]
        old = json.loads(Path("ledgecompare.json").read_text())[:64]
        control = list(pool.map(compare, range(379001, 379065)))
        assert all(
            [s, r[0]] == [t, out]
            for (s, r), (t, _, out) in zip(control, old, strict=True)
        )
        paths = [(winner, list(rows(run(winner))), unpack(winner))]
        print(trial(12345, 0, paths), flush=True)
        print(compare(12345), flush=True)
        out = list(pool.map(compare, range(398001, 398065)))
    Path("turnadapt.json").write_text(json.dumps(out) + "\n")
    print(
        sum(r[0][1][1] == 82 for s, r in out),
        sum(bool(r[0][2] and r[0][2][1] == 91) for s, r in out),
    )
