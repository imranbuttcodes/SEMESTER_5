import pandas as pd
import numpy as np

df = pd.read_csv('student-mat.csv', sep=';')


df['status'] = np.where(df['G3'] >= 10, 'Pass', 'Fail')

df['grade_evolution'] = df['G3'] - df['G1']

max_evolution = df['grade_evolution'].max()
most_improved = df[df['grade_evolution'] == max_evolution]

print(f"Highest Grade Evolution: {max_evolution}")
print(most_improved[['school', 'sex', 'age', 'G1', 'G2', 'G3', 'grade_evolution']])
