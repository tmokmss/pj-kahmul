import json
from concurrent.futures import ThreadPoolExecutor

from run import Path, encode, rows, run

keys = encode(Path("glide.txt").read_text())


def trial(case):
    jump, delay = case
    adjusted = bytearray(keys)
    for j in range(4816, 5025):
        k = 2 * j
        adjusted[k] = (keys[k] & ~64) | (keys[k - 2 * jump] & 64)
    a = adjusted[: 2 * (5116 + delay)]
    if delay > 0:
        a[10232:] = encode(f"lf{delay}")
    z = next(rows(run(a + keys[10232:], False)))
    return jump, delay, z[1], z[2], z[7]


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as pool:
        results = list(
            pool.map(trial, [(j, d) for j in range(-6, 7) for d in range(-6, 7)])
        )
    print([r for r in results if r[2] == 91])
    Path("glide_tolerance.json").write_text(json.dumps(results) + "\n")
    seeds = range(89321, 89385)
    comparison = {}
    for name in ("lap", "sidestep", "glide"):
        inputs = encode(Path(name + ".txt").read_text())
        with ThreadPoolExecutor(6) as pool:
            stops = list(
                pool.map(
                    lambda seed, inputs=inputs: next(
                        rows(run(inputs, False, seed=seed))
                    )[:8],
                    seeds,
                )
            )
        comparison[name] = dict(zip(seeds, stops, strict=True))
        print(name, {m: sum(r[1] == m for r in stops) for m in {r[1] for r in stops}})
    Path("glide_seeds.json").write_text(json.dumps(comparison) + "\n")
