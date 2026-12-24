import ast

from doubleblast import Path, ThreadPoolExecutor, rows, run, shoot


def start(c):
    r = next(
        r
        for r in rows(run(shoot(c)))
        if "322,336,184," in r[-1]
        and any(
            q.startswith("322,336,184,") and q.strip().endswith(",2")
            for q in r[-1].split("|")
        )
    )
    return r[2], r[0], -r[7], c


if __name__ == "__main__":
    cases = [
        z[-1]
        for z in ast.literal_eval(Path(".local/doubleblast").read_text())
        if z[0] == -2
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(start, cases))
    print(len(out), out[:3])
    Path(".local/earlyblast").write_text(repr(out))
