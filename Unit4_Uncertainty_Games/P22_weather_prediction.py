# (humidity, temperature, weather)
data = [("high","low","Rain"), ("high","mild","Rain"), ("high","high","Cloudy"),
        ("low","high","Sunny"), ("low","mild","Sunny"), ("low","low","Cloudy"),
        ("high","low","Rain"), ("low","high","Sunny")]

def predict(h, t):
    scores = {}
    for c in {d[2] for d in data}:
        rows = [d for d in data if d[2] == c]
        ph = (sum(d[0] == h for d in rows) + 1) / (len(rows) + 2)
        pt = (sum(d[1] == t for d in rows) + 1) / (len(rows) + 3)
        scores[c] = len(rows) / len(data) * ph * pt
    total = sum(scores.values())
    return {c: s / total for c, s in scores.items()}

for h, t in [("high", "low"), ("low", "high")]:
    r = predict(h, t)
    best = max(r, key=r.get)
    print(f"humidity={h}, temp={t} -> {best} ({r[best]:.2%})")
