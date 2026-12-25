from random import Random

from orbitturn import (
    Path,
    ThreadPoolExecutor,
    base,
    compact,
    encode,
    json,
    keyboard,
    score,
)


def mutate(b, g):
    a = bytearray(b)
    for _ in range(g.choice([1, 1, 1, 2, 3])):
        t = g.randrange(13766, 13931)
        n = g.choice([1, 1, 2, 2, 3, 4, 6, 8, 12, 16])
        mask = g.choice([3, 3, 12, 12, 15, 15, 64, 128])
        bits = g.choice(
            {
                3: [0, 1, 2],
                12: [0, 4, 8],
                15: [0, 1, 2, 4, 8, 5, 6, 9, 10],
                64: [0, 64],
                128: [0, 128],
            }[mask]
        )
        for i in range(t, min(t + n, 13931)):
            a[2 * i] = a[2 * i] & ~mask | bits
            if mask >= 64:
                a[2 * i + 1] = a[2 * i + 1] & ~mask | bits
                if mask == 128:
                    bits ^= 128
    return bytes(a)


def evaluate(b):
    p = score(b)
    if p:
        return (p[0], p[1], p[3], p[2], b)


if __name__ == "__main__":
    g = Random(251)
    beam = [base, encode(Path("orbitturn.txt").read_text())]
    seen = set()
    with ThreadPoolExecutor(6) as pool:
        for gen in range(24):
            jobs = set(beam)
            for _ in range(448):
                b = mutate(g.choice(beam), g)
                if b[2 * 13754 :] not in seen:
                    jobs.add(b)
                    seen.add(b[2 * 13754 :])
            out = sorted(filter(None, pool.map(evaluate, sorted(jobs))))
            keys = set()
            beam = []
            for hp, count, eyes, r, b in out:
                key = tuple((e[1], e[3]) for e in eyes), r[3] // 3072, r[4] // 3072
                if key not in keys:
                    keys.add(key)
                    beam.append(b)
                    if len(beam) == 12:
                        break
            print(gen, len(seen), out[0][:3], flush=True)
            assert beam[0] == keyboard(beam[0])
            Path("orbitbreed.txt").write_text(compact(beam[0]))
            Path("orbitbreed-search.json").write_text(
                json.dumps([[*v[:-1], compact(v[-1][2 * 13754 :])] for v in out[:12]])
                + "\n"
            )
            if out[0][0] == 0:
                break
