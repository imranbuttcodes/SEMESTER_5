import pandas as pd
from scipy import stats


df = pd.read_csv('student-mat.csv', sep=';')


mean_age = df['age'].mean()
std_age = df['age'].std()

print(f"Mean Age: {mean_age}")
print(f"Standard Deviation of Age: {std_age}")

df['age_zscore'] = stats.zscore(df['age'])

age_outliers = df[df['age_zscore'].abs() > 2.5]
print(age_outliers[['school', 'sex', 'age', 'age_zscore', 'G3']])