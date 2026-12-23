tree = [[[3, 5], [6, 9]], [[1, 2], [0, -1]]]

def search(node, maximizing, alpha, beta, prune, count):
    if isinstance(node, int):
        count[0] += 1
        return node
    best = float("-inf") if maximizing else float("inf")
    for child in node:
        v = search(child, not maximizing, alpha, beta, prune, count)
        if maximizing:
            best = max(best, v); alpha = max(alpha, v)
        else:
            best = min(best, v); beta = min(beta, v)
        if prune and beta <= alpha: break
    return best

for name, prune in [("Min-Max", False), ("Alpha-Beta", True)]:
    count = [0]
    v = search(tree, True, float("-inf"), float("inf"), prune, count)
    print(f"{name}: value={v}, leaves evaluated={count[0]}")
