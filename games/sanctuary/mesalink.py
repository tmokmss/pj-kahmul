from mesaflight import encode, keyboard, selected
from mesapair import Path, ThreadPoolExecutor, json, os, pair, product, rows, run

cases = json.loads(Path("mesapair-search.json").read_text())


def join(c):
    k, shot, j = c
    b = pair(cases[k][1])
    return (
        b[: 2 * shot]
        + keyboard(encode("lus"))
        + encode("l") * (j - shot - 1)
        + selected[2 * 8463 :]
    )


def test(c):
    b = join(c)
    j = c[2]
    p = next(rows(run(b[: 2 * (j + 25)], False)))
    if p[12] != 3 or p[11] != 10:
        return
    q = next(rows(run(b[: 2 * (j + 105)], False)))
    s = next(v for v in q[-1].split("|") if v.startswith("322,672,200,"))
    return [int(s.split(",")[3]), c, p[:15], q[:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = list(product(range(6), range(8631, 8645), range(8647, 8654)))
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(x[0] <= 968 for x in out), out[:2])
    Path("mesalink-search.json").write_text(json.dumps(out) + "\n")
