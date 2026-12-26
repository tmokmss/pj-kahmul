from ridgeescape import escape
from ridgefall import Path, ThreadPoolExecutor, json, slide


def test(s):
    return escape(s, lambda v, k: slide(v, k, (73, 112, 129)))


if __name__ == "__main__":
    print(test(317048)[-2:], flush=True)
    with ThreadPoolExecutor(4) as pool:
        data = list(pool.map(test, range(319001, 319065)))
    print(sum(len(r) >= 5 for r in data), [r[-2:] for r in data if len(r) == 8])
    Path("ridgefallcheck.json").write_text(json.dumps(data) + "\n")
