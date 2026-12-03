import pandas as pd


df = pd.read_csv('student-mat.csv', sep=';')

df['absences'] = df['absences'].fillna(df['absences'].mean())

walc_absences_corr = df[['Walc', 'absences']]

grouped = df.groupby('Walc')['G3'].mean()

print('Correlation:\n\n', walc_absences_corr)
print()
print('grouped data:\n\n', grouped)


