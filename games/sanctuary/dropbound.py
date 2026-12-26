import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from dropcorner import approach
from run import rows, run


def compare(seed):
    z = approach((40, 1, 2, 1))
    control = bytearray(z)
    control[2 * 333] &= 254
    control[2 * 334] &= 254
    control[2 * 335] &= 254
    result = []
    for v in (z, control):
        a = list(rows(run(v, seed=seed)))
        result.append([r[:11] for r in a if 333 <= r[0] <= 337])
    return result


if __name__ == "__main__":
    # 縦220px未満で右壁に接していると横285px以上。天井補正は横282px未満で発生する。
    limit = 285 * 512 - 0x5FF
    assert limit == 282 * 512 + 1
    for _, _, p, r in json.loads(Path("dropcorner-search.json").read_text()):
        if r[4] == 224 * 512 and r[10] & 2:
            assert p[4] >= 220 * 512 and r[3] < 282 * 512
    seeds = [12345, *range(297001, 297065)]
    with ThreadPoolExecutor(3) as pool:
        out = dict(zip(seeds, pool.map(compare, seeds)))
    print(len(out), len({str(r) for r in out.values()}), out[12345])
    Path("dropbound.json").write_text(json.dumps(out) + "\n")
