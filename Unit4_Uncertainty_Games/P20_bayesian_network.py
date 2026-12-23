from itertools import product
PB, PE = 0.001, 0.002
PA = {(True, True): 0.95, (True, False): 0.94, (False, True): 0.29, (False, False): 0.001}
PJ = {True: 0.90, False: 0.05}
PM = {True: 0.70, False: 0.01}

def p(prob, value): return prob if value else 1 - prob

def joint(b, e, a, j, m):
    return p(PB, b) * p(PE, e) * p(PA[b, e], a) * p(PJ[a], j) * p(PM[a], m)

print(f"P(J,M,A,~B,~E) = {joint(False, False, True, True, True):.6f}")
T = [True, False]
num = sum(joint(True, e, a, True, True) for e, a in product(T, T))
den = sum(joint(b, e, a, True, True) for b, e, a in product(T, T, T))
print(f"P(Burglary | John calls, Mary calls) = {num / den:.4f}")
