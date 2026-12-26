import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from tempfile import TemporaryDirectory

from gunburst import burst, save
from run import root, rows, run


def trial(seed):
    a = list(rows(run(v[: 2 * 7001], seed=seed, base=folder)))
    return [a[1600][:15], a[-1][:15]]


if __name__ == "__main__":
    v = burst((1, 7590, 1))
    with TemporaryDirectory(dir=".local") as tmp:
        p = Path(tmp).resolve()
        folder = p / "data"
        folder.symlink_to(root.parent)
        (p / "user").mkdir()
        (p / "user/Profile.dat").write_bytes(save)
        seeds = range(267001, 267033)
        with ThreadPoolExecutor(4) as pool:
            out = dict(zip(seeds, pool.map(trial, seeds)))
        print(
            sum(a[11:13] == [4, 3] for a, b in out.values()),
            sum(b[1] == 82 for a, b in out.values()),
        )
        Path("gunseeds.json").write_text(json.dumps(out) + "\n")
