from ridgeescape import best, compact, escape, rows, run
from ridgefall import Path, ThreadPoolExecutor, json, slide


def route(s, suffix, fight):
    def resume(v, k):
        v = slide(v, k, (73, 112, 129))
        b = list(rows(run(v, seed=s)))
        stage = next((r for r in b if r[1] == 85), None)
        if stage:
            v = v[: 2 * stage[0]] + suffix[2 * 11170 :]
            b = list(rows(run(v, seed=s)))
            assert b[stage[0]] == stage
            v = fight(v, b)
            if s == 317048 and __name__ == "__main__":
                Path("ridgeballos.txt").write_text(compact(v))
        return v

    return escape(s, resume)


def test(s):
    return route(s, best, lambda v, b: v)


if __name__ == "__main__":
    print(test(317048)[-2:], flush=True)
    with ThreadPoolExecutor(4) as pool:
        data = list(pool.map(test, range(320001, 320065)))
    print(sum(len(r) >= 5 for r in data), [r[-2:] for r in data if len(r) == 8])
    Path("ridgeballos.json").write_text(json.dumps(data) + "\n")
