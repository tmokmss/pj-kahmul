from pairwait import (
    Path,
    ThreadPoolExecutor,
    inspect,
    json,
    jump,
    keyboard,
    pair,
    score,
)


def compare(s):
    out = []
    for t in (768, 769):
        v = jump((t, 774, 4, 0)) + pair[1606:]
        assert keyboard(v) == v
        out.append(inspect(s, v, 3738))
    return [s, *out]


if __name__ == "__main__":
    with ThreadPoolExecutor(4) as pool:
        out = list(pool.map(compare, range(358001, 358065)))
    print([score([r[k] for r in out]) for k in (1, 2)])
    Path("pairturn.json").write_text(json.dumps(out) + "\n")
