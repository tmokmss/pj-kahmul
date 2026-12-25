from openalign import Counter, Path, ThreadPoolExecutor, ast, move, rows, run
from run import encode
from select_run import compact


def finish(c):
    case, t, right = c
    d = 10340 - case[0][1]
    b = move(case) + encode("f220")
    b[2 * (11364 - d) + 1] = 0
    b[2 * (t - d) + 1] = 2
    for i in range(11293 - d, 11293 - d + right):
        b[2 * i] = (b[2 * i] & ~1) | 2
    return b


def test(c):
    b = finish(c)
    r = next(rows(run(b, False)))
    return -int(r[1] == 91), r[2] if r[1] == 91 else -r[2], r[16], r[15], c


if __name__ == "__main__":
    options = ast.literal_eval(Path(".local/openalign").read_text())
    cases = [
        (z[-1], t, j) for z in options for t in (11314, 11330, 11346) for j in (6, 15)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    print(len(out), Counter(x[2] for x in out), out[:2])
    Path(".local/openfinish").write_text(repr(out))
    if out[0][0] < 0 and out[0][1] < 6955:
        b = finish(out[0][-1])
        n = next(r[0] for r in rows(run(b)) if r[1] == 91)
        Path("openfinish.txt").write_text(compact(b[: 2 * n]))
