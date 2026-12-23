def check(age, citizen, has_licence_test, qualified):
    return {
        "Voting": age >= 18 and citizen,
        "Driving": age >= 18 and has_licence_test,
        "Employment": age >= 18 and qualified,
    }

for person in [("Asha", 20, True, True, False), ("Rahul", 16, True, False, False)]:
    name, *data = person
    print(name)
    for k, ok in check(*data).items():
        print(f"  {k}: {'Eligible' if ok else 'Not eligible'}")
