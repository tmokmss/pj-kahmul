from pressrise import Path, ThreadPoolExecutor, best, compact, json, product, rise, test

if __name__ == "__main__":
    cases = list(product(range(9738, 9755), range(1, 12), range(42, 53)))
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(
        len(cases),
        len(out),
        sum(x[0] == -91 for x in out),
        out[:2],
        sorted(out, key=lambda x: x[2])[:2],
    )
    Path("pressfine-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91:
        _, _, t, c = out[0]
        Path("pressfine.txt").write_text(compact(rise(c)[: 2 * t] + best[19714:]))
