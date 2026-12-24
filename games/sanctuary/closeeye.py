import itertools
from concurrent.futures import ThreadPoolExecutor

from crossfire import Path, compact, delta, encode, rows, run

a = encode(Path(".local/cross").read_text())


def test(c):
    da, db, dc, dd = c
    b = (
        a[: 2 * (12006 - delta)]
        + encode(
            f"lf{5 + da} f{26 + db - da} rf{14 + dc - db} lf{2 + dd - dc} f{28 - dd}"
        )
        + a[2 * (12081 - delta) :]
    )
    r = next(rows(run(b + bytes(400), False)))
    if r[1] == 91:
        stop = next(z[0] for z in rows(run(b + bytes(400))) if z[1] == 91)
        return r[2], c, (b + bytes(400))[: 2 * stop]


if __name__ == "__main__":
    cases = sorted(
        [c for c in itertools.product(range(-4, 5), repeat=4) if 2 + c[3] - c[2] > 0],
        key=lambda c: sum(map(abs, c)),
    )
    with ThreadPoolExecutor(6) as pool:
        for i in range(0, len(cases), 64):
            wins = sorted(filter(None, pool.map(test, cases[i : i + 64])))
            if wins:
                print(i + 64, len(wins), wins[0][:2])
                Path(".local/paired-win").write_text(compact(wins[0][-1]))
                break
            if i >= 1984:
                break
