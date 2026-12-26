from pulsewing import (
    Path,
    ThreadPoolExecutor,
    encode,
    json,
    keyboard,
    new,
    route,
    salvo,
)
from select_run import compact


def test(s):
    def fight(v, b):
        r = next((r for r in b if r[1] == 87 and r[16] == 101), None)
        if r is None:
            return v
        w = salvo(v, r[0] - 8, (8, 1, 0)) + keyboard(encode("rf260"))
        if s == 319006:
            Path("pulsewing.txt").write_text(compact(w))
        return w

    return route(s, new, fight)


if __name__ == "__main__":
    cases = [317048, 319003, 319006, 319016, 319020, 319044, 320024, 322058]
    with ThreadPoolExecutor(4) as pool:
        data = list(pool.map(test, cases))
        print([(r[0], r[-1][7], r[-1][15:17]) for r in data], flush=True)
        fresh = list(pool.map(test, range(323001, 323129)))
    print([(r[0], r[-1][7], r[-1][15:17]) for r in fresh if len(r) == 8])
    Path("pulsewingcheck.json").write_text(json.dumps(data + fresh) + "\n")
