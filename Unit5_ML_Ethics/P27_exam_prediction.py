def predict(attendance, internal):   # internal out of 40
    score = 0.4 * attendance + 0.6 * (internal / 40 * 100)
    result = "Fail" if attendance < 50 or score < 40 else "Distinction" if score >= 75 else "Pass"
    return round(score, 1), result

for name, a, i in [("Asha", 92, 35), ("Ravi", 70, 22), ("Neha", 45, 30), ("Aman", 60, 8)]:
    print(name, a, i, "->", *predict(a, i))
