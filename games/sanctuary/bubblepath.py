from concurrent.futures import ThreadPoolExecutor
from itertools import product
from tempfile import TemporaryDirectory

from run import root, rows, run
from weaponroutes import Path, detail, generate, json, keys, os, replay, route

save, info = generate(route.replace("Weed:600,130", "Weed:202,600,130 Comu:301"))
assert info["weapons"] == [1, 10, 7, 12]
v = keys(4)


def early(q):
    z = bytearray(v)
    for i, offset in zip([1419, 1467, 1563, 1580], q):
        k = i + 2 + (i == 1580)
        z[2 * i + 1] &= 252
        z[2 * k + 1] &= 252
        for j in (i - 2, i):
            z[2 * (j + offset) + 1] |= 1
        for j in (k, k + 2):
            z[2 * (j + offset) + 1] |= 2
        if offset:
            for j in (0, 1):
                z[2 * k + j] &= 127
                z[2 * (k + offset) + j] |= 128
    return bytes(z)


def test(q):
    r = next(rows(run(early(q)[:3200], False, base=folder)))
    return [-r[13], q, r[:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    with TemporaryDirectory(dir=".local") as tmp:
        p = Path(tmp).resolve()
        folder = p / "data"
        folder.symlink_to(root.parent)
        (p / "user").mkdir()
        (p / "user/Profile.dat").write_bytes(save)
        with ThreadPoolExecutor(5) as pool:
            out = sorted(pool.map(test, product(range(-4, 3), repeat=4)))
        print(out[:1], sum(r[0] <= -41 for r in out))
        a = replay(early(out[0][1]), save)
        print(detail(a))
        Path("bubblepath.json").write_text(json.dumps([out, detail(a)]) + "\n")
