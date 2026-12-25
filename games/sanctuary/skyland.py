from run import encode
from skyguard import Path, ThreadPoolExecutor, ast, change, compact, rows, run

choices = [
    z[-1] for z in ast.literal_eval(Path(".local/skyguard").read_text()) if z[2] <= -15
]


def land(c):
    s, i, j = c
    b = change(s)
    t = s[0][0][1]
    b[2 * (t + 1163) : 2 * (t + 1215)] = encode(f"ujf{i} rjf{j} lf{52 - i - j}")
    return b


def test(c):
    b = land(c)
    r = next(rows(run(b, False)))
    if r[1] == 91:
        return r[2], -r[7], c


if __name__ == "__main__":
    cases = [
        (s, i, j)
        for s in choices
        for i in range(4, 21)
        for j in range(16, 36)
        if i + j < 52
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), out[:2])
    Path(".local/skyland").write_text(repr(out))
    if out:
        b = land(out[0][-1])
        t = next(r[0] for r in rows(run(b)) if r[1] == 91)
        Path("skyland.txt").write_text(compact(b[: 2 * t]))
