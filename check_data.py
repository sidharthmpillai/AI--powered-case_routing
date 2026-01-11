import pandas as pd

df = pd.read_csv("cases.csv")
print(pd.crosstab(df["impact"], df["priority"]))
