from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
X, y = make_classification(n_samples=300, n_features=8, flip_y=0.15, random_state=1)
Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.3, random_state=1)
print("depth  train  test")
for d in [1, 3, 5, 10, None]:
    m = DecisionTreeClassifier(max_depth=d, random_state=1).fit(Xtr, ytr)
    print(f"{str(d):5}  {m.score(Xtr, ytr):.2f}   {m.score(Xte, yte):.2f}")
print("Low depth = high bias (underfit); large train-test gap = high variance (overfit)")
