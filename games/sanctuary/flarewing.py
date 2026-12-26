from flarepass import Path, ThreadPoolExecutor, json, os, rows, run, trial
from pulsevolley import volley

data = json.loads(Path("flarepass.json").read_text())
jobs = [
    r
    for r in json.loads(Path("driftcarry.json").read_text())
    if r[0] in {d[0] for d in data["trials"] if d[4]}
]


def contact(r):
    _, v, a = trial(r, data["search"][0])
    p = next((p for p in a if p[1] == 87 and p[16] == 101), None)
    return [(v, p[0] - 8)] if p else []


def test(r):
    s = r[0]
    stats = []
    for v, k in contact(r):
        for q in [(1, 4, 1), (0, 4, 2), (1, 6, 3)]:
            w = volley(v, k, q)
            a = list(rows(run(w, seed=s).split(f"@ {k + 150} ", 1)[1]))
            hit = next((p[:19] for p in a if p[24] and p[16] in (221, 222)), None)
            stats.append([q, hit, a[-1][:19]])
    return [s, stats]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    with ThreadPoolExecutor(4) as pool:
        out = list(pool.map(test, jobs))
    for s, t in out:
        print(s, [(q, r[7], r[17] // 512, e[16]) for q, r, e in t if r])
    Path("flarewing.json").write_text(json.dumps(out) + "\n")
