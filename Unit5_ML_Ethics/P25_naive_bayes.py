from sklearn.naive_bayes import GaussianNB
X = [[2, 50], [3, 55], [4, 60], [6, 75], [7, 80], [8, 90]]   # study hours, attendance
y = ["Fail", "Fail", "Fail", "Pass", "Pass", "Pass"]
model = GaussianNB().fit(X, y)
for s in [[5, 72], [3, 52]]:
    probs = dict(zip(model.classes_.tolist(), model.predict_proba([s])[0].round(4).tolist()))
    print(s, "->", model.predict([s])[0], probs)
