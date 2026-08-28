import pandas as pd

data = {
    "marks": [10, 12, 13, 14, 15, 16, 17, 18, 50]
}

df = pd.DataFrame(data)

print(df)

Q1 = df["marks"].quantile(0.25)
print("Q1:", Q1)

Q3 = df["marks"].quantile(0.75)
print("Q3:", Q3)

IQR = Q3 - Q1
print("IQR:", IQR)
lower_limit = Q1 - 1.5 * IQR
upper_limit = Q3 + 1.5 * IQR
print("Lower limit:", lower_limit)
print("Upper limit:", upper_limit)

possible_outliers = df[
    (df["marks"] < lower_limit) |
    (df["marks"] > upper_limit)
]
print(possible_outliers)
