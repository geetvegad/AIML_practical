net = {"Tweety": {"is_a": "Canary"}, "Canary": {"is_a": "Bird", "color": "yellow"},
       "Bird": {"is_a": "Animal", "has": "wings", "can": "fly"}, "Animal": {"can_do": "breathe"}}

facts = {(n, r, v) for n, rels in net.items() for r, v in rels.items()}
while True:   # forward chaining: inherit along is_a
    new = {(x, r, v) for x, r1, y in facts if r1 == "is_a"
           for y2, r, v in facts if y2 == y} - facts
    if not new: break
    for f in sorted(new): print("Inferred:", *f)
    facts |= new
