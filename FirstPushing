import pandas as rb

data = {
    "marks": [20, 22, 23, 25, 26, 27, 28, 30, 32, 80]
}

df = rb.DataFrame(data)

print(df)

#Calculating possible outlier limits:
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

#Finding poddible outliers
possible_outliers = df[
    (df["marks"] < lower_limit) |
    (df["marks"] > upper_limit)
]
print(possible_outliers)