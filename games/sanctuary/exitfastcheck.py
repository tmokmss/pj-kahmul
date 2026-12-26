from functools import partial

from exitcheck import (
    Path,
    ThreadPoolExecutor,
    adjust,
    best,
    compare,
    counted,
    encode,
    folder,
    json,
    keyboard,
    menu,
    os,
    product,
    replay,
    rows,
    run,
)
from exitpair import pair
from ridgeverify import detail

fast = encode(Path("exitfast.txt").read_text())
four = encode(Path("exitfour.txt").read_text())


def control(mask):
    v = (fast if mask & 1 else best)[: 2 * 11091]
    v += fast[2 * 11091 : 2 * 11097] if mask & 2 else best[2 * 11091 : 2 * 11105]
    v += fast[2 * 11097 : 2 * 11212] if mask & 4 else best[2 * 11105 : 2 * 11220]
    if mask & 2:
        v += bytes([1, 0]) * 8
    v += best[2 * 11220 : 2 * 11290]
    v += best[2 * (11290 + 5 * bool(mask & 8)) :]
    if mask in (0, 15):
        assert v == (fast if mask else best)
    assert keyboard(v) == v
    d = detail(v)
    return [mask, d[0], d[2]]


def nearby(q):
    t, f, n = q
    v = bytearray(fast)
    for i in range(11089, 11096):
        v[2 * i : 2 * i + 2] = bytes([72, 64]) if t <= i < t + 2 else bytes([1, 0])
    for i in range(11119, 11124):
        v[2 * i : 2 * i + 2] = bytes([193, 192]) if i == f else bytes([65, 64])
    v = v[: 2 * 11290] + best[2 * (11290 + n) :]
    if q == (11091, 11121, 5):
        assert v == fast
    assert keyboard(v) == v
    return [q, next(rows(run(v, False)))[:17]]


if __name__ == "__main__":
    assert fast == pair((0, 5, 0, 12385)) and four == pair((0, 4, 0, 12384))
    story = []
    for z, ticks in [(four, 5769), (fast, 5768)]:
        a = list(rows(run(z)))
        b = replay(menu(adjust(z)), (folder / "door.dat").read_bytes())
        assert counted(a) == counted(b) and b[-1][1:3] == [91, ticks]
        story.append(b[-1][:17])
    os.environ["HAZARDS"] = "1"
    controls = [control(m) for m in range(16)]
    print(story, controls[-1], flush=True)
    with ThreadPoolExecutor(4) as pool:
        window = list(
            pool.map(
                nearby, product(range(11089, 11094), range(11119, 11124), range(3, 8))
            )
        )
        seeds = list(
            pool.map(
                partial(compare, versions=(best, four, fast)), range(374001, 374065)
            )
        )
    Path("exitfastcheck.json").write_text(
        json.dumps(
            {"controls": controls, "window": window, "seeds": seeds, "story": story},
            separators=(",", ":"),
        )
        + "\n"
    )
