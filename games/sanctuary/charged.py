import ast

from maxdrops import Path, ThreadPoolExecutor, dodge, rows, run
from select_run import compact


def trial(z):
    b = dodge(z[-1])
    r = next(rows(run(b, False)))
    if r[1] == 91:
        return r[2], -r[7], z[-1]


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as pool:
        out = sorted(
            filter(
                None,
                pool.map(trial, ast.literal_eval(Path(".local/maxdrops").read_text())),
            )
        )
    print(len(out), out[:3])
    b = dodge(out[0][-1])
    t = next(r[0] for r in rows(run(b)) if r[1] == 91)
    Path("charged.txt").write_text(compact(b[: 2 * t]))
