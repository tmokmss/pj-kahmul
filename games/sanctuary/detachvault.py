from detachpit import (
    Path,
    ThreadPoolExecutor,
    encode,
    json,
    keyboard,
    pit,
    product,
    rows,
    run,
)
from select_run import compact


def vault(c):
    x, n, g, u, h = c
    return (
        pit((302, 1, 16))[:1192]
        + encode("r") * x
        + keyboard(encode(f"rj{n} r{g} uj{u} r{h} rj24"))
    )


def test(c):
    b = vault(c)
    p = next(rows(run(b, False)))
    if p[2] >= 237 or p[7] != 50 or p[3] < 184 * 512:
        return
    a = next((r for r in rows(run(b)) if r[-1].startswith("Running(900")), None)
    if a:
        return [a[2], a[3], a[4], a[5], a[6], a[0], c]


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as pool:
        out = sorted(
            filter(
                None,
                pool.map(
                    test,
                    product(
                        range(3), range(23, 29), range(1, 6), range(12, 20), range(1, 7)
                    ),
                ),
            )
        )
    print(len(out), out[:3])
    Path("detachvault.json").write_text(json.dumps(out) + "\n")
    if out:
        Path(".local/vault.txt").write_text(compact(vault(out[0][-1])))
