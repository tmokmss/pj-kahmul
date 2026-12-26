from rockhandoff import Path, ThreadPoolExecutor, encode, json, median, rows, run, v

data = json.loads(Path("rockhandoff-257001.json").read_text())


def trial(seed):
    traces = [v] + [
        v[:4070] + encode(keys) + v[13212:] for s, l, t, p, keys in data if s == seed
    ]
    ret = []
    for b in traces:
        a = list(rows(run(b, seed=seed)))
        entry = next((r[:15] for r in a if r[1] == 82), None)
        ret.append([entry, a[-1][:15]])
    return ret


if __name__ == "__main__":
    seeds = range(257001, 257065)
    with ThreadPoolExecutor(5) as pool:
        out = dict(zip(seeds, pool.map(trial, seeds)))
    for i in range(3):
        print(
            i,
            sum(a[i][0] is not None for a in out.values()),
            sum(a[i][1][1] == 91 for a in out.values()),
        )
    d = [a[2][0][2] - a[1][0][2] for a in out.values() if a[1][0] and a[2][0]]
    print(len(d), sum(x < 0 for x in d), median(d))
    Path("rockpaircheck.json").write_text(json.dumps(out) + "\n")
