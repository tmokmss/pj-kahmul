import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path
from tempfile import TemporaryDirectory

from gunshaft import save, shot
from run import root, rows, run
from weaponroutes import detail, keyboard, replay


def burst(q):
    k, t, h = q
    z = bytearray(shot([4, 3]))
    z[7401] |= k
    z[14001] |= 3 - k
    for i in range(7590, 7640):
        for j in (0, 1):
            z[2 * i + j] = (z[2 * i + j] & 127) | 128 * (t <= i < t + h)
        z[2 * i + 1] &= 252
    return bytes(z)


def test(q):
    z = burst(q)
    r = next(rows(run(z[: 2 * 8030], False, base=folder)))
    m = re.search(r"\|322,1648,56,(\d+),(\d+)", r[-1])
    return [int(m[1]), int(m[2]), q, r[:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    with TemporaryDirectory(dir=".local") as tmp:
        p = Path(tmp).resolve()
        folder = p / "data"
        folder.symlink_to(root.parent)
        (p / "user").mkdir()
        (p / "user/Profile.dat").write_bytes(save)
        jobs = list(product([1, 2], range(7590, 7640), [1, 7, 13, 19, 25, 40]))
        with ThreadPoolExecutor(5) as pool:
            out = sorted(pool.map(test, jobs))
        print(len(out), sum(r[1] == 2 for r in out), out[:1])
        v = burst(out[0][2])
        assert keyboard(v) == v
        t = replay(v, save)
        print(t[7001][:15], detail(t))
        Path("gunburst.json").write_text(
            json.dumps([out, t[7001][:15], detail(t)]) + "\n"
        )
