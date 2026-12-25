from random import Random

from orbitturn import (
    Path,
    ThreadPoolExecutor,
    base,
    compact,
    encode,
    foe,
    json,
    keyboard,
    rows,
    run,
)


def evaluate(b):
    p = next(rows(run(b, False)))
    if p[7] < 3 or p[16] not in (313, 400, 401):
        return
    eyes = foe(p, 3)
    if p[16] in (400, 401):
        rank = (p[17] - 155322) // 938 - 16
    else:
        rank = sum(max(0, e[3] - 899) for e in eyes)
    return rank, eyes, p[:19], b


def mutate(v, g):
    b = bytearray(v)
    for _ in range(g.choice([1, 1, 2, 3])):
        t = g.randrange(g.choice([13850, 13880, 13900, 13915]), 13943)
        n = g.choice([1, 2, 3, 4, 6, 8, 12])
        mask = g.choice([3, 3, 12, 15, 15, 64, 128, 128])
        key = g.choice(
            {
                3: [0, 1, 2],
                12: [0, 4, 8],
                15: [0, 1, 2, 5, 6, 4, 8],
                64: [0, 64],
                128: [0, 128],
            }[mask]
        )
        for i in range(t, min(t + n, 13947)):
            b[2 * i] = b[2 * i] & ~mask | key
            if mask >= 64:
                b[2 * i + 1] = b[2 * i + 1] & ~mask | key
                if mask == 128:
                    key ^= 128
    return bytes(b)


if __name__ == "__main__":
    g = Random(77)
    beam = [
        base[: 2 * 13754] + encode(r[-1]) + keyboard(encode("rjf16"))
        for r in json.loads(Path("orbitbreed-search.json").read_text())
    ]
    seen = set()
    with ThreadPoolExecutor(6) as pool:
        for i in range(16):
            jobs = set(beam)
            for _ in range(330):
                b = mutate(g.choice(beam), g)
                if b[2 * 13850 :] not in seen:
                    jobs.add(b)
                    seen.add(b[2 * 13850 :])
            out = sorted(filter(None, pool.map(evaluate, sorted(jobs))))
            beam = []
            states = set()
            for rank, eyes, r, v in out:
                key = rank, r[3] // 2048, r[4] // 2048, tuple(e[3] for e in eyes)
                if key not in states:
                    states.add(key)
                    beam.append(v)
                if len(beam) == 10:
                    break
            best = beam[0]
            assert keyboard(best) == best
            print(i, len(seen), out[0][:2], out[0][2][16:18], flush=True)
            Path("orbitphase.txt").write_text(compact(best))
            Path("orbitphase-search.json").write_text(
                json.dumps([[*r[:3], compact(r[3][2 * 13754 :])] for r in out[:10]])
                + "\n"
            )
            if out[0][0] <= -12:
                break
