import os
import re
from collections import Counter
from concurrent.futures import ThreadPoolExecutor

from adaptive import aim, live, pilot, unpack
from run import Path, encode, rows, run, sys
from select_run import compact

os.environ["HAZARDS"] = "1"
keys = encode(Path("dual.txt").read_text())
commands = unpack(keys)
reference = list(rows(run(keys)))
starts = {
    r[1]: i for i, r in enumerate(reference) if i == 0 or r[1] != reference[i - 1][1]
}
ends = {r[1]: i for i, r in enumerate(reference)}


def event(r):
    return r[-1].split(" |", 1)[0]


def distance(r, t):
    if r[1] != t[1]:
        return 500
    return (
        (abs(r[3] - t[3]) + abs(r[4] - t[4])) / 512
        + (abs(r[5] - t[5]) + abs(r[6] - t[6])) / 112
        + abs(r[8] - t[8]) * 0.25
        + 13 * (r[11] != t[11])
        + 25 * (r[16] != t[16])
        + 24 * (r[22] != t[22])
        + 12 * (event(r) != event(t))
    )


def combat(r):
    return r[1] == 87 or r[1] == 82 and r[16] >= 100


def targets(r):
    return [
        tuple(map(int, m))
        for m in re.findall(r"\|(340|342|322),(-?\d+),(-?\d+),(\d+),(\d+)", r[-1])
        if (m[0] == "342" and m[4] == "21")
        or (m[0] == "340" and int(m[3]) > 0)
        or (m[0] == "322" and m[4] == "1")
    ]


class Tracker:
    def __init__(self, seed, pool):
        self.seed = seed
        self.pool = pool
        self.healed = False
        self.segment = []
        self.prediction = []
        self.next_check = 0
        self.map = None
        self.index = 0
        self.cooldown = 0
        self.stats = Counter()
        self.progress = []
        self.stall = 0
        self.plan = []

    def underground(self, r, a, i):
        # Project the next obstacle from the actual input history. Keep the timing
        # of jumps and weapon switches unless a different approach scores better.
        end = next(
            v
            for v in [3795, 4185, 4480, 5165, 5565, 5875, 6272, 6997, 7191, 7547, 7808]
            if v > i
        )
        prefix = encode(" ".join(a))
        part = keys[2 * i : 2 * end]
        goal = reference[end]
        options = [part]
        for n in [2, 6, 12]:
            options.extend([part[2 * n :], encode("f" + str(n)) + part])
        for direction in ("lf", "rf", "uf", "ljf", "rjf"):
            for n in (4, 12):
                options.append(encode(direction + str(n)) + part[2 * n :])
        normal_count = len(options)
        if not self.healed and r[7] < 20 and end <= 5165:
            options.extend(keys[2 * 5165 : 2 * 5382] + q for q in options[:7])

        def evaluate(q):
            z = next(rows(run(prefix + q, False, seed=self.seed)))
            if not z[7]:
                return -100000
            open_gates = {(x, y) for k, x, y, h, act in targets(z) if k == 322}
            pending = {(x, y) for k, x, y, h, act in targets(goal) if k == 322}
            return (
                -distance(z, goal)
                - 200 * len(open_gates - pending)
                + min(z[7], goal[7] + 5) * 3
                - z[2] * 0.1
            )

        scores = list(self.pool.map(evaluate, options))
        winner = max(range(len(options)), key=scores.__getitem__)
        if winner >= normal_count:
            self.healed = True
        self.stats["segments"] += 1
        if winner:
            self.stats["rerouted"] += 1
        self.index = end
        self.segment = unpack(options[winner])[::-1]

    def forecast(self, r, a, t):
        length = min(34, ends[r[1]] + 1 - t)
        prefix = encode(" ".join(a))
        normal = keys[t * 2 : (t + length) * 2]
        goal = reference[t + length]
        direction = "r" if goal[3] > r[3] else "l"
        opts = [normal]
        for move in (
            direction + "f",
            direction + "jf",
            "uf",
            "jf",
            "lf",
            "rf",
            "f",
            ".",
            "ujf",
        ):
            for n in (min(5, length), length):
                opts.append(encode(move + str(n)) + normal[2 * n :])

        def evaluate(option):
            z = next(rows(run(prefix + option, False, seed=self.seed)))
            if not z[7]:
                return -100000
            score = -distance(z, goal) + min(0, z[7] - r[7]) * 5
            if z[1] != r[1]:
                return 10000 if starts.get(z[1], -1) > t else -100000
            if combat(r):
                if r[16] in (311, 312, 313, 314):
                    score -= (
                        sum(
                            max(0, h - 899)
                            for k, x, y, h, state in targets(z)
                            if k == 342
                        )
                        * 0.9
                    )
                elif r[1] == 87 and not r[24] and r[16] == 1:
                    score -= sum(h for k, x, y, h, state in targets(z) if k == 340)
                elif z[16] == r[16]:
                    score += max(0, r[15] - z[15]) * 0.75
            return score

        opts = list(dict.fromkeys(opts))
        values = list(self.pool.map(evaluate, opts))
        j = max(range(len(opts)), key=values.__getitem__)
        self.stats["forecast"] += 1
        if j:
            self.stats["changed"] += 1
        return unpack(opts[j])[:12]

    def __call__(self, r, a):
        m = r[1]
        if m == 91 or m not in starts:
            return
        if self.map != m:
            self.index = starts[m]
            self.replan = m == 82 and (
                r[19] != reference[self.index][19] or r[7] != reference[self.index][7]
            )
            self.entered = len(a)
            self.progress.append((m, len(a), r[2], r[7]))
            self.map = m
            self.plan = []
            self.stall = 0
        if self.prediction:
            expected, action, index = self.prediction.pop()
            self.index = index
            if expected == r:
                return action
            self.prediction = []
        elapsed = len(a) - self.entered
        if elapsed > ends[m] - starts[m] + 1000:
            return
        if m == 81 and elapsed >= 64:
            if 1098 <= elapsed < 1108:
                return "."
            return pilot(r, a[self.entered + 64 :])
        if self.replan and (self.index < 7808 or self.segment):
            if not self.segment:
                if self.index == 5165:
                    if self.healed:
                        self.index = 5382
                    else:
                        self.segment = commands[5165:5382][::-1]
                        self.index = 5382
                if not self.segment:
                    self.underground(r, a, self.index)
            return self.segment.pop()
        i = min(self.index, ends[m])
        if len(a) >= self.next_check and (
            distance(r, reference[i]) > 6
            or combat(r)
            and r[15:19] != reference[i][15:19]
        ):
            self.next_check = len(a) + 200
            # Keep a viable continuation if it still reaches the legitimate finish.
            out = run(encode(" ".join(a)) + keys[i * 2 :] + bytes(160), seed=self.seed)
            if "SAVE " in out:
                future = list(rows(out))[len(a) :]
                self.prediction = [
                    (z, k, i + offset)
                    for offset, (z, k) in enumerate(
                        zip(future, commands[i:] + ["."] * 80)
                    )
                    if z[1] != 91
                ][::-1]
                self.stats["retained"] += 1
                return self.prediction.pop()[1]
        if distance(r, reference[i]) > 0:
            lo = max(starts[m], i - 5)
            hi = min(ends[m], i + 30)
            pos = min(
                range(lo, hi + 1),
                key=lambda j: distance(r, reference[j]) + 0.5 * abs(j - i),
            )
            if pos != i and self.stall < 5:
                self.stats["sync" + str(m)] += 1
                i = pos
                self.stall += 1
            else:
                self.stall = 0
        else:
            self.stall = 0
        self.index = i + 1
        t = reference[i]
        action = commands[i]
        if not (r[22] & 2):
            self.plan = []
            if event(r).startswith("WaitInput") and event(r) != event(t):
                return "s" if not a or "s" not in a[-1] else "."
            return action
        if self.plan:
            return self.plan.pop(0)
        err = distance(r, t)
        shifted = combat(r) and (r[15:19] != t[15:19] or targets(r) != targets(t))
        if (
            (err > 6 or shifted or r[7] < t[7] - 4)
            and len(a) >= self.cooldown
            and not (5007 <= i < 5382)
        ):
            self.cooldown = len(a) + 30
            self.plan = self.forecast(r, a, i)
            return self.plan.pop(0)
        if m == 82 and 5594 <= i < 5863 and "s" in action and "j" not in action:
            return aim(r, action.replace("u", ""))
        return action


def attempt(seed, delay=None):
    with ThreadPoolExecutor(6) as pool:
        tracker = Tracker(seed, pool)

        def choose(r, a):
            k = tracker(r, a)
            if delay and delay[0] <= len(a) < sum(delay):
                return "."
            return k

        s, r = live("", choose, 18000, seed)
        print(seed, delay, r[:8], tracker.progress, dict(tracker.stats), flush=True)
        return encode(s), r


if __name__ == "__main__":
    seed = int(sys.argv[1])
    k, r = attempt(seed)
    Path(".local/track" + str(seed)).write_text(compact(k))
    if seed == 12345:
        assert keys == k
