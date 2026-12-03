import pandas as pd


df = pd.read_csv('student-mat.csv', sep=';')

df['is_eligible'] = (df['absences'] < 5) & (df['G3'] > 12)

eligible_count = df['is_eligible'].sum()

print("Eligible Count:", eligible_count)
