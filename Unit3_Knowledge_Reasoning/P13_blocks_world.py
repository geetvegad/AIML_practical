def valid(on):
    """on = {block: what it rests on}"""
    supports = [s for s in on.values() if s != "table"]
    if len(supports) != len(set(supports)):
        return False                      # two blocks on one block
    for b in on:
        seen, x = set(), b
        while x != "table":
            if x in seen or x not in on:
                return False              # cycle or floating block
            seen.add(x); x = on[x]
    return True

def clear(on, b):
    return b not in on.values()

for state in [{"A": "table", "B": "A", "C": "B"},
              {"A": "table", "B": "A", "C": "A"},
              {"A": "B", "B": "A", "C": "table"}]:
    print(state, "->", "valid" if valid(state) else "invalid")
    if valid(state):
        print("  clear blocks:", [b for b in state if clear(state, b)])
