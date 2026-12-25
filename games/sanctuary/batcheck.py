from collections import Counter

from detachbat import Path, ThreadPoolExecutor, b, change, json, product, rows, run
from detachking import encode, keyboard, winner

best = change((1305, 70, 4))


def timing(c):
    return [c, next(rows(run(change(c), False)))[:10]]


def seed(s):
    return [next(rows(run(v, False, seed=s)))[:10] for v in [winner, best]]


def contacts(v, i):
    a = list(rows(run(v)))[i:]
    return [
        [j, *r[2:10], r[-1].split("|")[0]]
        for j, r in enumerate(a)
        if j > 1200 and (r[7] != a[j - 1][7] or j == 2051)
    ]


if __name__ == "__main__":
    assert best == keyboard(best) == encode(Path("batwalk.txt").read_text())
    with ThreadPoolExecutor(6) as pool:
        times = list(pool.map(timing, product(range(1303, 1308), range(68, 73), [4])))
        samples = dict(
            zip(range(239001, 239065), pool.map(seed, range(239001, 239065)))
        )
    print(
        Counter(r[2] for c, r in times if r[1] == 91),
        Counter((x[1], y[1]) for x, y in samples.values()),
    )
    result = {
        "timing": times,
        "seeds": samples,
        "old": contacts(winner, 11397),
        "control": contacts(b, 11606),
        "new": contacts(best, 11606),
    }
    Path("batcheck.json").write_text(json.dumps(result) + "\n")
