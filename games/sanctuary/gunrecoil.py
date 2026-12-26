import json
import os
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path
from tempfile import TemporaryDirectory

from gunshaft import save, shot
from run import root, rows, run
from weaponroutes import detail, keyboard, replay


def protect(q):
    a, b, k = q
    z = bytearray(shot([4, 3]))
    for i in (3700, 3705, a, b):
        z[2 * i + 1] |= {3700: 1, 3705: 2, a: k, b: 3 - k}[i]
    return bytes(z)


def test(q):
    z = protect(q)
    r = next(rows(run(z[: 2 * 6962], False, base=folder)))
    if r[1] == 82 and r[12] == 3 and r[11] == 4:
        return [-r[7], r[2], q, r[:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    z = bytearray(shot([4, 3]))
    a = replay(z, save)
    for i in range(1570, 1629):
        z[2 * i] = (z[2 * i] & 3) | 4 | 128
        z[2 * i + 1] = 128
    b = replay(z, save)
    assert keyboard(z) == z
    assert all(a[i][4] == b[i][4] for i in range(1570, 1630))
    print(a[1571][6], b[1571][6])
    with TemporaryDirectory(dir=".local") as tmp:
        p = Path(tmp).resolve()
        folder = p / "data"
        folder.symlink_to(root.parent)
        (p / "user").mkdir()
        (p / "user/Profile.dat").write_bytes(save)
        jobs = list(product(range(6465, 6483), range(6484, 6505), [1, 2]))
        with ThreadPoolExecutor(5) as pool:
            out = sorted(filter(None, pool.map(test, jobs)))
        print(len(out), out[:1])
        data = {"up": [a[1571][:15], b[1571][:15]], "base": detail(a), "protected": out}
        if out:
            t = replay(protect(out[0][2]), save)
            data["best"] = detail(t)
            print(detail(t))
        Path("gunrecoil.json").write_text(json.dumps(data) + "\n")
