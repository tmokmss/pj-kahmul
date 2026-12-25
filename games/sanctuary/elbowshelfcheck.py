from collections import Counter

from capslinkcheck import current, encode, keyboard
from elbowshelf import Path, ThreadPoolExecutor, json, paths, product, rows, run, shelf
from select_run import compact

chosen = shelf((14, 1464, 3, 2))


def compare(s):
    return [next(rows(run(v, False, seed=s)))[:10] for v in (current, chosen)]


def test(c):
    i, h, n = c
    v = shelf((14, i, h, n))
    return [c, next(rows(run(v, False)))[:10]]


if __name__ == "__main__":
    assert chosen == keyboard(chosen) == encode(compact(chosen))
    assert paths[14] == (-18, [4, 880, 32])
    result = []
    for _, _, c, *_ in json.loads(Path("elbowshelf-search.json").read_text()):
        result.append([c, next(rows(run(shelf(c), False)))[:15]])
    print(result, flush=True)
    assert result[1][1][1:3] == [91, 6068]
    Path("elbowshelf.txt").write_text(compact(chosen))
    with ThreadPoolExecutor(6) as pool:
        timing = list(pool.map(test, product(range(1462, 1467), range(1, 6), range(5))))
        seeds = dict(
            zip(range(245001, 245065), pool.map(compare, range(245001, 245065)))
        )
    print(
        Counter(r[2] for c, r in timing if r[1] == 91),
        Counter((a[1], b[1]) for a, b in seeds.values()),
    )
    Path("elbowshelfcheck.json").write_text(
        json.dumps({"finish": result, "timing": timing, "seeds": seeds}) + "\n"
    )
