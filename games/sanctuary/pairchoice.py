from collections import defaultdict

from pairturn import Path, ThreadPoolExecutor, compare, json, pair, score
from run import rows, run


def experience(s):
    return next(rows(run(pair[:1536], False, seed=s)))[13]


def test(s):
    xp = experience(s)
    return [*compare(s), xp, choice.get(xp, 1)]


if __name__ == "__main__":
    by = defaultdict(list)
    for r in json.loads(Path("pairturn.json").read_text()):
        by[experience(r[0])].append(r)
    choice = {
        x: max([1, 2], key=lambda k: score([r[k] for r in group]))
        for x, group in by.items()
    }
    print(choice, experience(12345))
    with ThreadPoolExecutor(4) as pool:
        out = list(pool.map(test, range(359001, 359065)))
    print([score([r[k or r[-1]] for r in out]) for k in [1, 2, 0]])
    Path("pairchoice.json").write_text(
        json.dumps({"choices": choice, "test": out}) + "\n"
    )
