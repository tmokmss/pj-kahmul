from bladetiming import (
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


def swap(c):
    t, n = c
    z = bytearray(v)
    z[2 * t + 1] |= 2
    z[2 * (t + n) + 1] |= 1
    return bytes(z)


def test(c):
    z = swap(c)
    r = next(rows(run(z[: 2 * 8435], False, base=folder)))
    if r[7] and r[3] < 1780 * 512 and r[4] > 205 * 512 and r[2] == 2350:
        a = next(rows(run(z, False, base=folder)))
        return [-a[1], a[2], c, r[:15], a[:15]]


if __name__ == "__main__":
    jobs = list(product(range(8224, 8286), range(2, 33, 2)))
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
    Path("bladerocket.json").write_text(json.dumps(out) + "\n")
