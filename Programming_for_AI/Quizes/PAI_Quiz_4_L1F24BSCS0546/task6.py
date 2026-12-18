import pandas as pd

df = pd.read_csv('student-mat.csv', sep=';')


df_with_id = df.reset_index().rename(columns={'index': 'student_id'})

df_demographics = df_with_id[['student_id', 'age', 'sex', 'address']]
df_grades = df_with_id[['student_id', 'G1', 'G2', 'G3']]

df_merged = pd.merge(df_demographics, df_grades, on='student_id', how='inner')

print(f"Original row count: {len(df)}")
print(f"Merged row count:   {len(df_merged)}")

