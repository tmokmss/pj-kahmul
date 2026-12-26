from driftrock import detach, product
from driftrockcheck import (
    Path,
    ThreadPoolExecutor,
    best,
    json,
    keyboard,
    rows,
    run,
    z,
)


def shifted(q):
    i, j, k = q
    w = bytearray(detach(z, i)[: 2 * 6050] + best[2 * 6050 :])
    for n in range(6064, 6076):
        w[2 * n] = (w[2 * n] & 191) + 64 * (n not in (j, k))
        w[2 * n + 1] = (w[2 * n + 1] & 191) + 64 * (n not in (j, k))
    assert keyboard(w) == w
    return bytes(w)


def test(q):
    return next(rows(run(shifted(q), False)))[:17]


if __name__ == "__main__":
    assert shifted((5323, 6066, 6073)) == best
    jobs = list(product(range(5321, 5326), range(6064, 6069), range(6071, 6076)))
    with ThreadPoolExecutor(4) as pool:
        out = list(zip(jobs, pool.map(test, jobs)))
    print(len(out), [(q, r[2]) for q, r in out if r[1] == 91])
    Path("drifttolerance.json").write_text(json.dumps(out) + "\n")
