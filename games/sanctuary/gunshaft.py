import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path
from tempfile import TemporaryDirectory

from run import root, rows, run
from weaponroutes import keys, profile

v = bytearray(keys(4))
for i in range(768, 1630):
    v[2 * i + 1] &= 252
save = profile(4, False)[0]


def shot(q):
    z = v.copy()
    for i, t in zip([775, 811, 1421, 1469, 1512, 1565, 1583], q):
        for k in (0, 1):
            z[2 * i + k] &= 127
            z[2 * (i + t) + k] |= 128
    return bytes(z)


def test(q):
    r = next(rows(run(shot(q)[:3200], False, base=folder)))
    return [-r[12], -r[13], q, r[:15]]


if __name__ == "__main__":
    with TemporaryDirectory(dir=".local") as tmp:
        p = Path(tmp).resolve()
        folder = p / "data"
        folder.symlink_to(root.parent)
        (p / "user").mkdir()
        (p / "user/Profile.dat").write_bytes(save)
        with ThreadPoolExecutor(5) as pool:
            a = sorted(pool.map(test, product(range(-15, 6), range(-10, 6))))
            print(a[0], flush=True)
            jobs = [x[2] + q for x in a[:1] for q in product(range(-3, 2), repeat=5)]
            b = sorted(pool.map(test, jobs))
            print(b[0], flush=True)
        Path("gunshaft.json").write_text(json.dumps([a, b]) + "\n")
