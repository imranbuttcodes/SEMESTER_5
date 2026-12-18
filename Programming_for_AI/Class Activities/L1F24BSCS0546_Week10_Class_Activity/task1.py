import numpy as np
import pandas as pd


df = pd.read_csv("student-mat.csv", sep=";")

cols = ["absences", "studytime"]

for col in cols:
  drop_idx = df[col].sample(frac=0.10, random_state=42).index
  df.loc[drop_idx, col] = np.nan


df_median = df.fillna({
    'absences': df['absences'].median(),
    'studytime': df['studytime'].mode()[0]
})



df_random_range = df.copy()

min_val = int(df_random_range['absences'].min())

max_val = int(df_random_range['absences'].max())

missing_count = df_random_range['absences'].isna().sum()

random_values = np.random.randint(min_val, max_val + 1, size=missing_count)


df_random_range.loc[df_random_range['absences'].isna(), 'absences'] = random_values



df_ffill = df.copy()

df_ffill['absences'] = df_ffill['absences'].ffill().bfill()




print("Original Curropted\n")
numeric_cols = df.select_dtypes(include='number')
iqr = numeric_cols.quantile(0.75) - numeric_cols.quantile(0.25)
print(numeric_cols.mean())
print("STD:",numeric_cols.std())
print("IQR:",iqr)

print("*"*10)
print("COPY A (Median)\n")
numeric_cols = df_median.select_dtypes(include='number')
iqr = numeric_cols.quantile(0.75) - numeric_cols.quantile(0.25)
print(numeric_cols.mean())
print("STD:",numeric_cols.std())
print("IQR:",iqr)
print("*"*10)

print("COPY B (df_random_range)\n")

numeric_cols = df_random_range.select_dtypes(include='number')
iqr = numeric_cols.quantile(0.75) - numeric_cols.quantile(0.25)
print(numeric_cols.mean())
print("STD:",numeric_cols.std())
print("IQR:",iqr)
print("*"*10)

print("COPY C (df_ffill)\n")

numeric_cols = df_ffill.select_dtypes(include='number')
iqr = numeric_cols.quantile(0.75) - numeric_cols.quantile(0.25)
print(numeric_cols.mean())
print("STD:",numeric_cols.std())
print("IQR:",iqr)
print("*"*10)