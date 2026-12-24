import ast
from collections import Counter

from select_run import compact
from thirdjump import Path, ThreadPoolExecutor, base, build, rows, run

choices = [
    c for hp, c in ast.literal_eval(Path(".local/thirdjump").read_text()) if hp == 968
]


def join(c):
    i, n = c
    return build(choices[i])[: 2 * (4123 - n)] + base[2 * 4123 :]


def test(c):
    r = next(rows(run(join(c), False)))
    return -r[1], r[2], -r[7], c, r[3] // 512, r[4] // 512


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as pool:
        out = sorted(
            pool.map(test, [(i, n) for i in range(len(choices)) for n in range(1, 47)])
        )
    print(Counter(-z[0] for z in out), out[:3])
    Path(".local/thirdreturn").write_text(repr(out))
    if out[0][0] == -91:
        Path(".local/thirdwin").write_text(compact(join(out[0][3])))
