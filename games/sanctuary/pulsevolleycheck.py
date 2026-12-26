from pulsevolley import rows, run, volley
from pulsewingcheck import Path, ThreadPoolExecutor, json, new, route


def compare(s):
    stats = []

    def fight(v, b):
        r = next((r for r in b if r[1] == 87 and r[16] == 101), None)
        if r is None:
            return v
        k = r[0] - 8
        for q in [(1, 4, 1), (0, 4, 2), (1, 6, 3)]:
            w = volley(v, k, q)
            a = list(rows(run(w, seed=s).split(f"@ {k + 150} ", 1)[1]))
            hit = next((p[:19] for p in a if p[24] and p[16] in (221, 222)), None)
            stats.append([q, hit, a[-1][:19]])
        return w

    d = route(s, new, fight)
    return [s, len(d), stats]


if __name__ == "__main__":
    with ThreadPoolExecutor(4) as pool:
        out = list(pool.map(compare, range(324001, 324129)))
    ok = [r for r in out if r[2]]
    print(
        sum(r[1] == 8 for r in out),
        len(ok),
        [sum(bool(r[2][i][1]) for r in ok) for i in range(3)],
    )
    Path("pulsevolleycheck.json").write_text(json.dumps(out) + "\n")
