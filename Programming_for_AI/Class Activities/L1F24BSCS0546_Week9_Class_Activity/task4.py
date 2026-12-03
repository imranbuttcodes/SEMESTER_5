import pandas as pd


df = pd.read_csv('student-mat.csv', sep=';')


df = df[df['G3'] == 0]

print(df)