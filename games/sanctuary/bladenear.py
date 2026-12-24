from bladegate import (
    Path,
    Random,
    TemporaryDirectory,
    ThreadPoolExecutor,
    profile,
    re,
    root,
    rows,
    run,
    src,
    struct,
)
from run import encode


def test(c):
    i, j, h, n, t = c
    b = bytearray(src[: 2 * i] + encode(f"l{j} lj{h} l{n} lj45 lf120"))
    for k in range(2 * t, 7600, 2):
        b[k] &= 127
        b[k + 1] = int(k == 2 * t)
        if (k - 2 * t) % 4 == 2:
            b[k] |= 128
    r = next(rows(run(b[:7600], False, base=folder)))
    z = re.search(r"322,1648,56,(\d+),(\d+)", r[-1])
    if z and r[7]:
        return -int(z[2]), int(z[1]), -r[7], r[3] // 512, r[4] // 512, c


if __name__ == "__main__":
    g = Random(727)
    cases = [
        (
            g.randint(3675, 3706),
            g.randint(1, 13),
            g.randint(6, 48),
            g.randint(1, 8),
            g.randint(3690, 3760),
        )
        for _ in range(1200)
    ]
    with TemporaryDirectory(dir=".local") as tmp:
        p = Path(tmp).resolve()
        (p / "data").symlink_to(root.parent)
        (p / "user").mkdir()
        data = profile("G")
        struct.pack_into("<I", data, 76, 9)
        (p / "user/Profile.dat").write_bytes(data)
        for name, folder in [("H", p / "data"), ("G", None)]:
            with ThreadPoolExecutor(6) as pool:
                out = sorted(filter(None, pool.map(test, cases)))
            print(name, len(out), sum(z[0] == -2 for z in out), out[:2], flush=True)
            Path(".local/near" + name).write_text(repr(out))
