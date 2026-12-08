import os
import sys
from bisect import bisect_right


def solve_dp_cap(items, W):
    dp = [0] * (W + 1)
    for wi, vi in items:
        if wi > W:
            continue
        # new[w] = max(dp[w], dp[w-wi] + vi); RHS built fully before assign.
        dp[wi:] = [b + vi if b + vi > a else a
                   for a, b in zip(dp[wi:], dp)]
    return dp[W]


def solve_dp_val(items, total_v, W):
    INF = 1 << 62
    dp = [INF] * (total_v + 1)
    dp[0] = 0
    cur = 0
    for wi, vi in items:
        cur += vi
        # new[v] = min(dp[v], dp[v-vi] + wi); RHS built fully before assign.
        dp[vi:cur + 1] = [b + wi if b + wi < a else a
                          for a, b in zip(dp[vi:cur + 1], dp)]
    for v in range(total_v, -1, -1):
        if dp[v] <= W:
            return v
    return 0


def solve_mitm(items, W):
    # Meet-in-the-middle: guaranteed n <= 30 when this is reached.
    half = len(items) // 2
    left = items[:half]
    right = items[half:]

    def subsets(part):
        subs = [(0, 0)]
        for wi, vi in part:
            subs += [(w + wi, v + vi) for (w, v) in subs if w + wi <= W]
        return subs

    a = subsets(left)
    b = subsets(right)
    b.sort()
    # Prune b to Pareto-optimal: increasing weight, strictly increasing value.
    pw = []
    pv = []
    best = -1
    for w, v in b:
        if v > best:
            pw.append(w)
            pv.append(v)
            best = v
    ans = 0
    for w, v in a:
        room = W - w
        i = bisect_right(pw, room) - 1
        if i >= 0:
            cand = v + pv[i]
            if cand > ans:
                ans = cand
    return ans


def main():
    in_dir = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    name = None
    for fn in os.listdir(in_dir):
        if fn.endswith('.in'):
            name = fn
            break
    if name is None:
        return
    with open(os.path.join(in_dir, name), 'rb') as f:
        data = f.read()
    it = iter(map(int, data.split()))
    t = next(it, 0)
    out = []
    ap = out.append
    for _ in range(t):
        n = next(it)
        W = next(it)
        items = []
        sw = 0
        sv = 0
        for _ in range(n):
            wi = next(it)
            vi = next(it)
            if wi <= W and vi > 0:
                items.append((wi, vi))
                sw += wi
                sv += vi
        if not items:
            ap('0')
            continue
        if sw <= W:
            ap(str(sv))
            continue
        nn = len(items)
        cost_cap = nn * W
        cost_val = nn * sv
        if cost_cap <= 2500000 and cost_cap <= cost_val:
            ap(str(solve_dp_cap(items, W)))
        elif cost_val <= 2500000:
            ap(str(solve_dp_val(items, sv, W)))
        elif cost_cap <= 2500000:
            ap(str(solve_dp_cap(items, W)))
        else:
            ap(str(solve_mitm(items, W)))
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-3] + '.out'), 'w') as f:
        f.write('\n'.join(out))
        if out:
            f.write('\n')


if __name__ == '__main__':
    main()
