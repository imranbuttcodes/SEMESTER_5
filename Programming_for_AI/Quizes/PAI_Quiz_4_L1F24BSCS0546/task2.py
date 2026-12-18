import pandas as pd
import numpy as np

df = pd.read_csv('student-mat.csv', sep=';')


high_achievers = df.loc[
    (df['school'] == 'GP') & (df['G3'] > 15), 
    ['age', 'sex', 'studytime', 'G3']
].reset_index(drop=True)

print(high_achievers.head())
