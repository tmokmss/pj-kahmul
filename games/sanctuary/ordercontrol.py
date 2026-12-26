from ordercheck import (
    Path,
    ThreadPoolExecutor,
    best,
    gaze,
    json,
    keyboard,
    product,
    rows,
    run,
)


def control(q):
    phase, wait, left, fire = q
    v = bytearray(gaze)
    if wait:
        v[2 * 17443 : 2 * 17468] = bytes(50)
    if left:
        for i in range(17748, 17754):
            v[2 * i] = (v[2 * i] & 252) | 1
    if fire:
        v[2 * 17758 : 2 * 17774] = best[2 * 17749 : 2 * 17765]
    if phase:
        v = best[: 2 * 16682] + v[2 * 16691 :]
    assert keyboard(v) == v
    if all(q):
        assert v + bytes(8) == best
    if not any(q):
        assert v == gaze
    a = list(rows(run(v + bytes(100))))
    return [
        q,
        [
            next((r[:19] for r in a if r[1] == 87 and r[16] == k), None)
            for k in [222, 311, 400, 421, 1001]
        ],
        a[-1][:17],
    ]


if __name__ == "__main__":
    with ThreadPoolExecutor(4) as pool:
        out = list(pool.map(control, product([0, 1], repeat=4)))
    print([(x[0], x[-1][1:3]) for x in out])
    Path("ordercontrol.json").write_text(json.dumps(out) + "\n")
