from driftcarry import trial as carry
from flareexit import encode, exitkeys, keyboard, lift
from flareup import upward
from flarewing import Path, ThreadPoolExecutor, data, json, os, rows, run, trial, volley

fixed = encode(Path("flareup.txt").read_text())


def replay(s):
    direct = next(rows(run(fixed, False, seed=s)))[:19]
    r = carry(s)
    entry, _, press = r[4]
    result = [s, direct, entry, press]
    if not press:
        return result
    _, v, a = trial(r, data["search"][0])
    p = next((p for p in a if p[1] == 87 and p[16] == 101), None)
    result.append(a[-1][:19])
    if not p:
        return result
    stats = []
    for q in [(1, 4, 1), (0, 4, 2), (1, 6, 3)]:
        w = volley(v, p[0] - 8, q)
        b = list(rows(run(w, seed=s)))
        hit = next((t for t in b if t[24] and t[16] in (221, 222)), None)
        record = [q, b[-1][:19]]
        if hit:
            z = exitkeys(lift(w, hit[0], (218, 3, "r", "d")), (144, 1390, 60, "r"))
            c = list(rows(run(z, seed=s)))
            record.extend([hit[:19], c[-1][:19]])
            eye = next((t for t in c if t[1] == 87 and t[16] == 400), None)
            if eye:
                end = upward(z[: 2 * eye[0]], (47, 125, 97))
                assert keyboard(end) == end
                record.append(next(rows(run(end, False, seed=s)))[:19])
        stats.append(record)
    return [*result, stats]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    with ThreadPoolExecutor(5) as pool:
        out = list(pool.map(replay, range(331001, 331033)))
    print(
        {r[1][1] for r in out},
        sum(r[2][1] == 82 for r in out),
        sum(bool(r[3]) for r in out),
        sum(len(r) > 4 and r[4][1] == 87 for r in out),
        sum(len(r) == 6 for r in out),
        [(r[0], len(t)) for r in out if len(r) == 6 for t in r[-1] if len(t) > 2],
    )
    Path("flarehold.json").write_text(json.dumps(out) + "\n")
