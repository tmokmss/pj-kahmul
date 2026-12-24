from quickgate import base
from quickpress import Path, ThreadPoolExecutor, ast, attack, encode, rows, run
from select_run import compact


def leave(z):
    _, _, d, w, c = z
    b = attack(c)[: 2 * d]
    b += encode("u4 uf68 rf43 f8 l55 f41")
    if w == 10:
        b[2 * d + 1] = 2
    return b + base[2 * 6957 :]


def test(z):
    b = leave(z)
    r = next(rows(run(b, False)))
    return -int(r[1] == 91), r[2] if r[1] == 91 else -r[2], r[1], -r[7], z


if __name__ == "__main__":
    cases = ast.literal_eval(Path(".local/quickpress").read_text())
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    print(len(out), sum(z[0] < 0 for z in out), out[:2])
    Path(".local/quickexit").write_text(repr(out))
    if out and out[0][0] < 0:
        b = leave(out[0][-1])
        t = next(r[0] for r in rows(run(b)) if r[1] == 91)
        Path("quickexit.txt").write_text(compact(b[: 2 * t]))
