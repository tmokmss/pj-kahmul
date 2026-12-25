from delaygatecheck import Path, ThreadPoolExecutor, best, json, product, rows, run
from keymap import keyboard
from run import encode


def fall(c):
    t, h, s, r = c
    b = bytearray(
        best[: 2 * t] + keyboard(encode(f"dj l{h} .{r - t - h - 1} r{825 - r}"))
    )
    b[2 * s : 2 * s + 4] = keyboard(encode("ls q"))
    return b


def test(c):
    b = fall(c)
    p = next(rows(run(b, False)))
    if p[13] < 15 or p[4] < 432 * 512:
        return
    a = list(rows(run(b).split("@ 787 ", 1)[1]))
    ground = next((r for r in a if r[4] == 432 * 512 and r[10] & 8), None)
    if ground:
        return [ground[0], c, ground[:15]]


if __name__ == "__main__":
    jobs = list(
        product(range(752, 762), range(5, 16, 2), range(773, 784), range(780, 792, 2))
    )
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:2])
    Path("capsfall-search.json").write_text(json.dumps(out) + "\n")
