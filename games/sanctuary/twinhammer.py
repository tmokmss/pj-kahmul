from keymap import keyboard
from trimlimit import compact
from twinchest import Path, ThreadPoolExecutor, chest, json, product, rows, run

states = {}
for _, _, c, r, _ in json.loads(Path("twinchest-search.json").read_text()):
    states.setdefault(tuple(r[3:7]), c)
opts = sorted(states.values())


def modify(c):
    k, lo, hi = c
    b = chest(opts[k])
    for i in range(10101, 10113):
        for j in [2 * i, 2 * i + 1]:
            b[j] = (b[j] & 191) | (64 if 10104 + lo <= i < 10109 + hi else 0)
    return b


def test(c):
    r = next(rows(run(modify(c)[:20768], False)))
    if r[7] > 0 and r[16] >= 101:
        return [r[15], -r[16], c, r[:19]]


if __name__ == "__main__":
    jobs = list(product(range(len(opts)), range(-2, 3), range(-2, 3)))
    print(len(opts), len(jobs), flush=True)
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(out), sum(r[0] == 0 for r in out), out[:2])
    Path("twinhammer-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == 0:
        b = modify(out[0][2])
        assert keyboard(b) == b
        Path("twinhammer.txt").write_text(compact(b))
