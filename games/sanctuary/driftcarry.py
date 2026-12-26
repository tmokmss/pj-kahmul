from driftpair import (
    Path,
    ThreadPoolExecutor,
    control,
    crossing,
    json,
    os,
    retry,
    rows,
    run,
    switches,
)
from ridgepresscheck import approach


def carry(s, entry):
    r, keys = entry
    if r[1] != 82:
        return [r, None, None]
    d, inputs = approach(s, [s, None, r], keys)
    if inputs is None:
        return [r, None, None]
    a = list(rows(run(inputs[2], seed=s)))
    return [r, d[3], next((p[:19] for p in a if p[1] == 82 and p[16] == 101), None)]


def trial(s):
    d, v = crossing((s, 0, 11))
    a = list(rows(run(v, seed=s)))
    starts = sorted({k for k, hit, x in switches(a, v)})
    first = carry(s, (d[2], v))
    result = [s, starts, first]
    for method in (control, retry):
        choices = [(d[2], v)]
        for k in starts:
            w, b = method(s, v, k)
            choices.append((b[-1][:15], w))
        chosen = max(choices, key=lambda p: (p[0][1] == 82, p[0][7], -p[0][2]))
        result.append(first if chosen == choices[0] else carry(s, chosen))
    return result


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    with ThreadPoolExecutor(4) as pool:
        out = list(pool.map(trial, range(329001, 329065)))
    print(sum(len(r[1]) for r in out))
    for i in range(2, 5):
        print(
            sum(r[i][0][1] == 82 for r in out),
            sum(r[i][1] != None for r in out),
            sum(r[i][2] != None for r in out),
            sum(r[i][2][7] >= 20 for r in out if r[i][2]),
        )
    Path("driftcarry.json").write_text(json.dumps(out) + "\n")
