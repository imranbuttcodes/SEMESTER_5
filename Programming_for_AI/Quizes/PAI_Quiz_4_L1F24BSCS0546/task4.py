import pandas as pd

df = pd.read_csv('student-mat.csv', sep=';')


grouped_data = df.groupby(['romantic', 'internet'])['G3'].agg(['mean', 'median'])
print(grouped_data)
