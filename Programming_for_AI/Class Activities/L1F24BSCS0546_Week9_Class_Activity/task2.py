from posixpath import sep
import pandas as pd


df = pd.read_csv('student-mat.csv', sep=';')

df = df[['absences', 'G3']]

df = df.iloc[::10]

correlation = df.corr()

print(correlation)