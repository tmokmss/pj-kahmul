from detachbat import Path, ThreadPoolExecutor, change, compact, json, product, test

if __name__ == "__main__":
    cases = [
        c
        for c in product(range(1240, 1690, 5), [4, 10, 20, 40, 70, 100], [0, 4, 8])
        if c[0] + c[1] <= 1690
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    print(len(out), sum(x[0] == -91 for x in out), out[:3])
    Path("batwalk-search.json").write_text(json.dumps(out) + "\n")
    if out[0][0] == -91:
        Path("batwalk.txt").write_text(compact(change(out[0][-1])))
