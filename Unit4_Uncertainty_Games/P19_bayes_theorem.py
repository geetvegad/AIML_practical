p_d, sens, spec = 0.01, 0.95, 0.90
p_pos = sens * p_d + (1 - spec) * (1 - p_d)
p_neg = 1 - p_pos
print(f"P(Positive) = {p_pos:.4f}")
print(f"P(Disease | Positive) = {sens * p_d / p_pos:.4f}")
print(f"P(Disease | Negative) = {(1 - sens) * p_d / p_neg:.5f}")
