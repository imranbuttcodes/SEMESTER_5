import pandas as pd

df = pd.read_csv('student-mat.csv', sep=';')


pivot_table = pd.pivot_table(
    df,
    values='absences',
    index='studytime',
    columns='Dalc',
    aggfunc='mean',
    fill_value=0
)

print(pivot_table)
