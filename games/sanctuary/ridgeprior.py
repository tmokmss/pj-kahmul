from ridgeprime import Path, ThreadPoolExecutor, base, compact, fire, json, test

if __name__ == "__main__":
    jobs = [
        (i, d)
        for i in range(7467, 8500)
        if not 7732 <= i < 7940
        for d in ([0, 132] if base[2 * i] & 128 else [128])
        if d != base[2 * i] & 140
    ]
    with ThreadPoolExecutor(4) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] == -91 for r in out), out[:1])
    Path("ridgeprior-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91:
        Path("ridgeprior.txt").write_text(compact(fire(out[0][2])))
