import os
from bisect import bisect_right


def solve(items, capacity, total_weight, total_value):
    if total_weight <= capacity:
        return total_value
    n = len(items)
    cap_cost = n * capacity
    val_cost = n * total_value
    mitm_cost = (1 << (n // 2)) * max(1, n) if n <= 30 else 10**30
    if cap_cost <= val_cost and cap_cost <= mitm_cost:
        dp = [0] * (capacity + 1)
        for w, v in items:
            for c in range(capacity, w - 1, -1):
                x = dp[c - w] + v
                if x > dp[c]:
                    dp[c] = x
        return dp[capacity]
    if val_cost <= mitm_cost:
        inf = capacity + 1
        dp = [inf] * (total_value + 1)
        dp[0] = 0
        reach = 0
        for w, v in items:
            for x in range(reach + v, v - 1, -1):
                candidate = dp[x - v] + w
                if candidate < dp[x]:
                    dp[x] = candidate
            reach += v
        for x in range(total_value, -1, -1):
            if dp[x] <= capacity:
                return x
    # Enumerate only subsets that can still fit in the knapsack.
    def subsets(part):
        pairs = [(0, 0)]
        for w, v in part:
            pairs += [(a + w, b + v) for a, b in pairs if a + w <= capacity]
        return pairs
    left = subsets(items[:n // 2])
    right = subsets(items[n // 2:])
    right.sort()
    weights = []
    values = []
    best = -1
    for w, v in right:
        if v > best:
            weights.append(w)
            values.append(v)
            best = v
    answer = 0
    for w, v in left:
        candidate = v + values[bisect_right(weights, capacity - w) - 1]
        if candidate > answer:
            answer = candidate
    return answer


def main():
    input_dir = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
    output_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    name = next(name for name in os.listdir(input_dir) if name.endswith('.in'))
    with open(os.path.join(input_dir, name), 'rb') as f:
        data = iter(map(int, f.read().split()))
    t = next(data)
    answers = []
    for _ in range(t):
        n = next(data)
        capacity = next(data)
        items = []
        tw = tv = 0
        for _ in range(n):
            w = next(data)
            v = next(data)
            if w <= capacity and v:
                items.append((w, v))
                tw += w
                tv += v
        answers.append(str(solve(items, capacity, tw, tv)))
    with open(os.path.join(output_dir, name[:-3] + '.out'), 'w') as f:
        f.write('\n'.join(answers) + '\n')


if __name__ == '__main__':
    main()
