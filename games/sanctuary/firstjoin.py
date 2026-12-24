from collections import Counter

from firstthird import Path, ThreadPoolExecutor, ast, join, rows, run
from select_run import compact


def trial(c):
    b = join(c)
    r = next(rows(run(b, False)))
    return -r[1], r[2], -r[7], c, r[3] // 512


if __name__ == "__main__":
    cases = sorted(
        {z[2] for z in ast.literal_eval(Path(".local/firstthird").read_text())}
    )
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(trial, cases))
    print(len(out), Counter(-z[0] for z in out), out[:3])
    Path(".local/firstjoin").write_text(repr(out))
    if out[0][0] == -91:
        Path(".local/firstwin").write_text(compact(join(out[0][3])))
