from twinlate import Path, ThreadPoolExecutor, json, options, os, test

if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    pairs = sorted(
        [
            c
            for s, c, hp, r in json.loads(Path("twinstrike-search.json").read_text())
            if hp[0] <= 968
        ],
        key=lambda c: options[c[0]][0] + c[1] + c[2],
    )
    jobs = [(c, i) for c in pairs[:120] for i in range(9044, 9059)]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, jobs))
    print(
        len(out),
        sum(v[-1][14] == 21 for v in out),
        sum(v[0] <= 968 for v in out),
        out[:2],
    )
    Path("twinearly-search.json").write_text(json.dumps(out) + "\n")
