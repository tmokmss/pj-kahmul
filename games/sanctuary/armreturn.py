from concurrent.futures import ThreadPoolExecutor
from itertools import product
from tempfile import TemporaryDirectory

from armroles import Path, adjust, b, generate, json, keyboard, menu, route, rows, run
from run import root

v = menu(adjust(b))


def change(c):
    t, j, turn, start = c
    z = bytearray(v)
    for i in range(8224, 8336):
        x = 2 if i < turn else 9
        if t <= i < t + 56 and i != t + j:
            x |= 64
        if i >= start and (i - start) % 2 == 0:
            x |= 128
        z[2 * i : 2 * i + 2] = bytes((x, x & 192))
    return bytes(z)


def test(c):
    z = change(c)
    r = next(rows(run(z[: 2 * 8435], False, base=folder)))
    if r[7] and r[3] < 1780 * 512 and r[4] > 205 * 512 and r[2] == 2350:
        a = next(rows(run(z, False, base=folder)))
        return [-a[1], a[2], c, r[:15], a[:15]]


if __name__ == "__main__":
    assert keyboard(v) == v == change((8262, 2, 8323, 8224))
    jobs = list(
        product(
            range(8254, 8271, 2),
            [1, 2, 4],
            range(8317, 8334, 3),
            [8224, 8235, 8250, 8270, 8290],
        )
    )
    data = {}
    with TemporaryDirectory(dir=".local") as tmp:
        p = Path(tmp).resolve()
        folder = p / "data"
        folder.symlink_to(root.parent)
        (p / "user").mkdir()
        for name, events in [
            ("blade", route.replace("Little:200 ", "")),
            ("nemesis", route),
        ]:
            save, info = generate(events)
            (p / "user/Profile.dat").write_bytes(save)
            with ThreadPoolExecutor(5) as pool:
                out = sorted(filter(None, pool.map(test, jobs)))
            data[name] = out
            print(
                name,
                len(jobs),
                len(out),
                sum(r[0] == -91 for r in out),
                out[:1],
                flush=True,
            )
    Path("armreturn.json").write_text(json.dumps(data) + "\n")
