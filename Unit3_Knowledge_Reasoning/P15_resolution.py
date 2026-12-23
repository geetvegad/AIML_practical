# Facts in CNF: Man(Socrates), ~Man(x) | Mortal(x). Prove Mortal(Socrates).
def is_var(t): return t.islower()

def unify(a, b):
    s = {}
    for x, y in zip(a, b):
        x, y = s.get(x, x), s.get(y, y)
        if x == y: continue
        if is_var(x): s[x] = y
        elif is_var(y): s[y] = x
        else: return None
    return s

def resolve(c1, c2):
    for l1 in c1:
        for l2 in c2:
            if l1[0] != l2[0] and l1[1] == l2[1]:
                s = unify(l1[2], l2[2])
                if s is not None:
                    rest = (c1 - {l1}) | (c2 - {l2})
                    yield frozenset((n, p, tuple(s.get(a, a) for a in args)) for n, p, args in rest), s

def prove(kb, negated_goal):
    clauses = set(kb) | {negated_goal}
    while True:
        new = set()
        for a in clauses:
            for b in clauses:
                if a == b: continue
                for r, s in resolve(a, b):
                    if not r:
                        print("Empty clause derived, unifier:", s)
                        return True
                    new.add(r)
        if new <= clauses: return False
        clauses |= new

# literal = (negated, predicate, args)
kb = [frozenset({(False, "Man", ("Socrates",))}),
      frozenset({(True, "Man", ("x",)), (False, "Mortal", ("x",))})]
goal = frozenset({(True, "Mortal", ("Socrates",))})
print("Theorem proved" if prove(kb, goal) else "Cannot prove")
