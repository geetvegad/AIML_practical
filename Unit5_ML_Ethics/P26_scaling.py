import pandas as pd
from sklearn.preprocessing import MinMaxScaler, StandardScaler
df = pd.DataFrame({"age": [18, 22, 30, 45, 60], "salary": [15000, 25000, 40000, 60000, 90000]})
print("Original:\n", df)
for name, sc in [("Min-Max", MinMaxScaler()), ("Standardized", StandardScaler())]:
    print(f"\n{name}:\n", pd.DataFrame(sc.fit_transform(df), columns=df.columns).round(3))
