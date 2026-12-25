from pressdoor import Path, ThreadPoolExecutor, a, encode, rows, run


def move(c):
    i, j, k = c
    return a[: 2 * 8087] + encode(f"rs{i} rjs{j} rs rjs50 rs{k} rjs rs rjs50 rs45")


def test(c):
    r = next(rows(run(move(c), False)))
    if "500," in r[-1][:30]:
        return r[2] - 4742, r[3], r[4], c


if __name__ == "__main__":
    cases = [(i, j, k) for i in range(1, 6) for j in range(1, 10) for k in range(5, 24)]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(out), out[:3])
    Path(".local/ballentry").write_text(repr(out))
