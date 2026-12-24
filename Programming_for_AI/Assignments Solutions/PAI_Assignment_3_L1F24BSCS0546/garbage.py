
import pandas as pd

df = pd.DataFrame({
    'name': ['Alice', 'Bob', 'Charlie'],
    'age': [25, 30, 35],
    'city': ['Lahore', 'Karachi', 'Islamabad']
})

df_no_col = df.drop(columns=['city', 'age'])

print(df_no_col)
print('\n')
df_no_cols = df.drop(['age', 'city'], axis=1)

print(df_no_cols)
print('\n')
df_no_row = df.drop(index=0)

print(df_no_row)
print('\n')
df_no_rows = df.drop([0, 2], axis=0)

print(df_no_rows)
print('\n')