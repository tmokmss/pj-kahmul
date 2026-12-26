from pairfinishcheck import (
    Path,
    ThreadPoolExecutor,
    finish,
    json,
    jump,
    keyboard,
    pair,
    rows,
    run,
)


def wait(s):
    v = pair[:1548] + bytes.fromhex("0200") * 10
    a = list(rows(run(v, seed=s)))
    j = next((i for i in range(774, 785) if a[i][13] >= 11), 784)
    return j - 774


def move(d):
    v = jump((769, 774 + d, 4, 0)) + pair[1606:]
    assert keyboard(v) == v
    return v


def inspect(s, v, k):
    a = list(rows(run(v[: 2 * k], seed=s)))
    return [a[k - 2196][:15], a[-1][:15]]


def train(s):
    d = wait(s)
    return [s, d, [inspect(s, move(n), 3738 + n) for n in range(d + 1)]]


def evaluate(s):
    d = min(limit, wait(s))
    return [
        s,
        d,
        inspect(s, finish, 3740),
        inspect(s, pair, 3738),
        inspect(s, move(d), 3738 + d),
    ]


def score(rs):
    return [
        sum(r[1][1] == 81 and r[0][13] >= 31 for r in rs),
        sum(r[0][13] for r in rs),
        sum(r[1][1] == 81 for r in rs),
    ]


if __name__ == "__main__":
    assert wait(12345) == 0 and move(0) == pair
    with ThreadPoolExecutor(4) as pool:
        training = list(pool.map(train, range(356001, 356065)))
        scores = [score([rs[min(d, c)] for _, d, rs in training]) for c in range(11)]
        limit = max(range(11), key=lambda c: scores[c])
        print(limit, scores, flush=True)
        test = list(pool.map(evaluate, range(357001, 357065)))
    print([score([r[i] for r in test]) for i in [2, 3, 4]], sum(r[1] for r in test))
    Path("pairwait.json").write_text(
        json.dumps(
            {"scores": scores, "limit": limit, "training": training, "test": test}
        )
        + "\n"
    )
