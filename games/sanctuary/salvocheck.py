import json
from collections import Counter
from itertools import product

from bonusround import shoot
from eyeammo import a, encode
from eyesalvo import Path, ThreadPoolExecutor, ast, make, rows, run
from firebank import burst

best = ast.literal_eval(Path(".local/eyesalvo").read_text())[0][-1]
inputs = [a]
for name, b in [
    (
        "bonusround",
        shoot(a, ast.literal_eval(Path(".local/bonusround").read_text())[0][-1]),
    ),
    ("firebank", burst(ast.literal_eval(Path(".local/firebank").read_text())[0][-1])),
    ("eyesalvo", make(best)),
]:
    keys = encode(Path(name + ".txt").read_text())
    assert keys == b[: len(keys)]
    inputs.append(keys)


def trial(c):
    if isinstance(c, int):
        return c, *[next(rows(run(b, False, seed=c)))[:8] for b in inputs]
    t, p, w, i, j = best
    l, m, n = c
    b = make((t + l, p, w, i + m, j + n))
    return c, next(rows(run(b, False)))[:8]


if __name__ == "__main__":
    with ThreadPoolExecutor(5) as pool:
        timing = list(pool.map(trial, product(range(-2, 3), repeat=3)))
        seeds = list(pool.map(trial, range(154001, 154129)))
    print(
        Counter(r[1] for _, r in timing), Counter(r[2] for _, r in timing if r[1] == 91)
    )
    print(Counter(tuple(r[1] for r in s[1:]) for s in seeds))
    Path("salvocheck.json").write_text(
        json.dumps({"timing": timing, "seeds": seeds}) + "\n"
    )
