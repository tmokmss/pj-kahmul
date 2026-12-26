from wallfinish import Path, ThreadPoolExecutor, json, land, product, rows, run
from wallreserve import keyboard, new


def place(q):
    v = new[: 2 * 37] + land(new[2 * 37 :], *q)
    assert keyboard(v) == v
    return v


def test(q):
    r = next(rows(run(place(q) + bytes(120), False)))
    if r[1] == 91:
        return [r[2], q, r[:17]]


if __name__ == "__main__":
    assert place((8, 0, 17714)) == new
    jobs = list(product(range(19), [0, *range(17718, 17726)], range(17710, 17720)))
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:1])
    Path("wallland.json").write_text(json.dumps(out) + "\n")
