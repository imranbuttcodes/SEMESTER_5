from posixpath import sep
import pandas as pd


df = pd.read_csv('student-mat.csv', sep=';')

df = df[(df['school'] == 'GP') & (df['G3'] >= 10)]

print(df.head(10))