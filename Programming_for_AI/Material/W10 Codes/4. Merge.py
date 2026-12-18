import pandas as pd
import numpy as np

# Load dataset (using Math students as example)
df = pd.read_csv('student-mat.csv', sep=';')


# Scenario: Some students are in both Math and Por classes.
df_mat = pd.read_csv('student-mat.csv', sep=';')
df_por = pd.read_csv('student-por.csv', sep=';')

print(df_mat.head())
print()
print(df_por.head())
print()
print()
# We merge on common demographic columns to find "dual-subject" students
common_cols = ["school","sex","age","address","famsize","Pstatus","Medu","Fedu","Mjob","Fjob","reason","nursery","internet"]
combined_df = pd.merge(df_mat, df_por, on=common_cols, suffixes=('_mat', '_por'))
# print(f"Students enrolled in both subjects:\n\n {combined_df.head()}")

print(combined_df.columns)
# import pandas as pd

# employees = pd.DataFrame({
#     'emp_id': [1, 2, 3, 4],
#     'name': ['Alice', 'Bob', 'Charlie', 'David'],
#     'dept_id': ['D1', 'D2', 'D1', 'D4']
# })

# departments = pd.DataFrame({
#     'dept_id': ['D1', 'D2', 'D3'],
#     'dept_name': ['Engineering', 'Marketing', 'HR']
# })


# inner_df = employees.merge(departments, on='dept_id', how='inner')

# print(inner_df)