from mesalink import Path, ThreadPoolExecutor, join, json, keyboard, rows, run
from select_run import compact

routes = [
    c for hp, c, *_ in json.loads(Path("mesalink-search.json").read_text()) if hp <= 968
]


def test(c):
    b = join(c)
    assert keyboard(b) == b
    p = next(rows(run(b, False)))
    return [-p[1], p[2], c, p[:15]]


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, routes))
    print(len(out), sum(x[0] == -91 for x in out), out[:2])
    Path("mesafull-search.json").write_text(json.dumps(out) + "\n")
    if out[0][0] == -91:
        Path("mesafull.txt").write_text(compact(join(out[0][2])))
