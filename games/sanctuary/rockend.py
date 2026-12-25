from rockgap import base
from rocklift import Path, ThreadPoolExecutor, ast, fly, rows, run
from select_run import compact


def merge(c):
    s, i = c
    return fly(s)[: 2 * (s[0][1] + 220)] + base[2 * i :]


def test(c):
    b = merge(c)
    n = (len(b) - len(base)) // 2
    r = next(rows(run(b[: 2 * (3469 + n)], False)))
    if r[1] == 82 and r[7]:
        return r[2], -r[7], c


if __name__ == "__main__":
    starts = ast.literal_eval(Path(".local/rocklift").read_text())[:65]
    cases = [(z[-1], i) for z in starts for i in range(2804, 2835, 2)]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(out), sum(z[0] < 1965 and z[1] <= -40 for z in out), out[:2])
    Path(".local/rockend").write_text(repr(out))
    if out:
        b = merge(out[0][-1])
        t = next(r[0] for r in rows(run(b)) if r[1] == 82)
        Path("rockend.txt").write_text(compact(b[: 2 * t]))
