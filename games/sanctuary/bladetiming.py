from armreturn import (
    Path,
    TemporaryDirectory,
    ThreadPoolExecutor,
    generate,
    json,
    product,
    root,
    route,
    rows,
    run,
    v,
)


def shift(c):
    t, n, mode = c
    z = bytearray(v)
    for i in range(t, t + n):
        z[2 * i] &= 127
        z[2 * i + 1] &= 127
        if mode and (i - t) % 2 == 0:
            z[2 * i] |= 128
            z[2 * i + 1] |= 128
    return bytes(z)


def test(c):
    z = shift(c)
    r = next(rows(run(z[: 2 * 8435], False, base=folder)))
    if r[7] and r[3] < 1780 * 512 and r[4] > 205 * 512 and r[2] == 2350:
        a = next(rows(run(z, False, base=folder)))
        return [-a[1], a[2], c, r[:15], a[:15]]


if __name__ == "__main__":
    jobs = list(
        product(range(7984, 8146, 2), [2, 4, 6, 8, 12, 16, 22, 32, 48, 64], [0, 1])
    )
    with TemporaryDirectory(dir=".local") as tmp:
        p = Path(tmp).resolve()
        folder = p / "data"
        folder.symlink_to(root.parent)
        (p / "user").mkdir()
        save, info = generate(route.replace("Little:200 ", ""))
        (p / "user/Profile.dat").write_bytes(save)
        with ThreadPoolExecutor(5) as pool:
            out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] == -91 for r in out), out[:1])
    Path("bladetiming.json").write_text(json.dumps(out) + "\n")
