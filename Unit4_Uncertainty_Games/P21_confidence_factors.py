def combine(a, b):
    if a >= 0 and b >= 0: return a + b * (1 - a)
    if a < 0 and b < 0: return a + b * (1 + a)
    return (a + b) / (1 - min(abs(a), abs(b)))

# rule: (evidence, rule CF)
evidence = {"fever": 0.8, "cough": 0.6, "no_bodyache": 0.5}
rules = [("fever", 0.7), ("cough", 0.5), ("no_bodyache", -0.4)]
cf = 0
for e, r in rules:
    c = evidence[e] * r
    cf = combine(cf, c)
    print(f"after {e}: CF(flu) = {cf:.3f}")
