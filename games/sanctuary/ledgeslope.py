from ledgehit import Path, ThreadPoolExecutor, hit, json, keyboard, product, rows, run

pre = hit((5113, 2, 5165))
pre[10880:10892] = bytes([2, 0]) * 2 + bytes([66, 64, 2, 0]) + bytes([66, 64]) * 2


def slope(q):
    first, boost, end = q
    v = (
        pre[: 2 * 5693]
        + bytes([2, 0]) * (first - 5693)
        + bytes([66, 64]) * (boost - first - 1)
        + bytes([2, 0])
        + bytes([66, 64]) * (end - boost)
        + pre[2 * 5765 : 2 * 5984]
        + bytes([2, 0]) * (5990 - end - 219)
        + pre[2 * 5990 :]
    )
    v[2 * 5985 : 2 * 5990] = pre[2 * 5985 : 2 * 5990]
    assert len(v) == len(pre) and keyboard(v) == v
    return v


def test(q):
    v = slope(q)
    p = next(rows(run(v[: 2 * 5985], False)))
    if p[7] == 40 and p[3] > 757000:
        a = list(rows(run(v)))
        return [q, p[:15], a[min(7271, len(a) - 1)][:15], a[-1][:15]]


if __name__ == "__main__":
    assert slope((5693, 5723, 5765)) == pre
    jobs = list(product(range(5693, 5696), range(5718, 5730), range(5758, 5767)))
    with ThreadPoolExecutor(4) as pool:
        out = list(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sorted(out, key=lambda r: -r[2][3])[:2])
    Path("ledgeslope.json").write_text(json.dumps(out) + "\n")
