from combat import foe
from select_run import compact
from shortorbit import (
    Path,
    ThreadPoolExecutor,
    encode,
    json,
    keyboard,
    rows,
    run,
    shift,
)


def evaluate(job):
    prefix, ammo, move = job
    b = prefix + keyboard(encode(move))
    r = next(rows(run(b, False)))
    if r[7] < 3 or r[16] not in (311, 312, 313, 400, 401):
        return
    eyes = foe(r, 3)
    hp = sum(max(0, e[3] - 899) for e in eyes)
    x, y = r[3] / 512, r[4] / 512
    if r[11] == 10:
        ammo = r[14]
    dist = min((abs(x - e[1]) + abs(y - e[2]) for e in eyes), default=0)
    score = (
        hp
        + dist * 0.5
        - min(18, r[7]) * 3
        + max(0, 8 - ammo) * 30
        + max(0, y - r[18] / 512 - 85) * 0.4
    )
    return (score, hp, r[:19], ammo, b)


if __name__ == "__main__":
    beam = [(bytes(shift(n)[: 2 * 13754]), 10, 12) for n in (38, 40, 41)]
    history = []
    with ThreadPoolExecutor(6) as pool:
        for step in range(15):
            jobs = []
            for b, ammo, weapon in beam:
                for key in [
                    "r",
                    "l",
                    "u",
                    "d",
                    "ru",
                    "rd",
                    "lu",
                    "ld",
                    "rj",
                    "lj",
                    "uj",
                    "dj",
                    "j",
                    "",
                ]:
                    swap = "q" if weapon == 10 else ""
                    jobs.append((b, ammo, f"{key}f{swap} {key or '.'} {key}f10"))
                    if ammo > 7 and key in ["l", "r", "d", "u", "rj", "lj"]:
                        swap = "p" if weapon == 12 else ""
                        jobs.append((b, ammo, f"{key}f{swap} {key or '.'} {key}f10"))
                    if key in ["r", "l", "u", "d"]:
                        jobs.append((b, ammo, f"{key}f4 {key}jf8"))
            results = sorted(filter(None, pool.map(evaluate, jobs)))
            if not results:
                break
            seen = set()
            beam = []
            for score, hp, r, ammo, b in results:
                key = r[3] // 7168, r[4] // 7168, r[7] // 6, r[11], hp // 25
                if key in seen:
                    continue
                seen.add(key)
                beam.append((b, ammo, r[11]))
                if len(beam) == 22:
                    break
            best = min(results, key=lambda a: a[1])
            origin = next(
                n for n in (38, 40, 41) if shift(n)[: 2 * 13754] == best[4][: 2 * 13754]
            )
            history.append(
                [
                    len(jobs),
                    len(results),
                    best[1],
                    best[2],
                    best[3],
                    compact(best[4][2 * 13754 :]),
                    origin,
                ]
            )
            print(step, history[-1][:3], best[2][7], best[3], flush=True)
            if not best[1]:
                break
    Path("orbitbeam-check.json").write_text(json.dumps(history) + "\n")
