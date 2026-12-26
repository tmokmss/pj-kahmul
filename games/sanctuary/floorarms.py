import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path
from tempfile import TemporaryDirectory

from run import root, rows, run
from weaponroutes import keys, profile


def shot(q):
    j, t, d = q
    v = bytearray(source[: 2 * 8010])
    if arm in (9, 10, 12):
        v[2 * 7880 + 1] |= 1 if arm == 10 else 2
    for i in range(7882, 8009):
        x, y = v[2 * i : 2 * i + 2]
        fire = i < t if arm == 13 else t <= i < t + 57 and (i - t) % d == 0
        x = (x & 127) + 128 * fire
        if 7924 <= i and j:
            x = 8 + 128 * fire + 64 * (j <= i < j + 6 or j + 7 <= i < j + 22)
        v[2 * i : 2 * i + 2] = bytes([x, (y & 60) | (x & 192)])
    r = next(rows(run(bytes(v), False, base=folder)))
    m = re.search(r"\|322,1792,136,(\d+),(\d+)", r[-1])
    return [int(m[1]), int(m[2]), q, r[:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    results = {}
    with TemporaryDirectory(dir=".local") as tmp:
        p = Path(tmp).resolve()
        folder = p / "data"
        folder.symlink_to(root.parent)
        (p / "user").mkdir()
        for arm in (1, 13, 4, 9, 10, 12):
            main = arm if arm in (1, 13, 4) else 1
            source = keys(main)
            (p / "user/Profile.dat").write_bytes(profile(main, arm == 9)[0])
            jobs = list(
                product(
                    [0, 7924, 7932, 7940, 7950],
                    range(7924, 7982),
                    [1] if arm in (13, 4) else [2, 4],
                )
            )
            with ThreadPoolExecutor(5) as pool:
                a = sorted(pool.map(shot, jobs))
            print(arm, len(a), sum(r[1] == 2 for r in a), a[0], flush=True)
            results[arm] = a
    Path("floorarms.json").write_text(json.dumps(results) + "\n")
