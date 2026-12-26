from ledgearcshot import os, re
from shelfpulse import (
    Path,
    ThreadPoolExecutor,
    glide,
    json,
    keyboard,
    product,
    pulse,
    rows,
    run,
)


def launch(job):
    q, t, f, offset = job
    w = bytearray(pulse(q) if q[-1] > 1000 else glide(q))
    for i in range(t, 1770):
        fire = i in (f, f + 4)
        x = 1 + 64 * (i != f + offset) + 4 * (i < f + offset and not fire) + 128 * fire
        w += bytes([x, (x & 192) + 2 * (i == f - 1) + (i == f + 5)])
    assert keyboard(w) == w
    return w


def test(job):
    w = launch(job)
    a = rows(run(w).split("@ " + str(len(w) // 2 - 57) + " ", 1)[1])
    p = next((r for r in a if re.search(r"\|322,1648,56,\d+,2\b", r[-1])), None)
    if p:
        return [p[2], job, p[:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = [
        (q, p[2], f, d)
        for q, p, r in json.loads(Path("shelfpulse.json").read_text())
        if r and r[2] <= 1719
        for f, d in product(range(1715, 1719), range(-1, 2))
    ]
    with ThreadPoolExecutor(4) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:2])
    Path("shelflaunch.json").write_text(json.dumps(out) + "\n")
