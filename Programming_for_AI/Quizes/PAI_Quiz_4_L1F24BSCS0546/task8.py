import pandas as pd

df = pd.read_csv('student-mat.csv', sep=';')


Q1 = df['absences'].quantile(0.25)
Q3 = df['absences'].quantile(0.75)
IQR = Q3 - Q1

lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR

print(f"Q1: {Q1}, Q3: {Q3}, IQR: {IQR}")
print(f"Lower Bound: {lower_bound}, Upper Bound: {upper_bound}")

is_outlier = (df['absences'] < lower_bound) | (df['absences'] > upper_bound)
absence_outliers = df[is_outlier]
normal_absences = df[~is_outlier]

print(f"Number of absence outliers: {len(absence_outliers)}")
print(absence_outliers[['school', 'sex', 'age', 'absences', 'G3']].head())


