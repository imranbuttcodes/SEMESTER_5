import pandas as pd

# Sample student data
df = pd.DataFrame({
    'school': ['GP', 'GP', 'MS', 'MS'],
    'sex': ['F', 'M', 'F', 'M'],
    'G3': [15, 12, 14, 10],
    'absences': [4, 2, 6, 8]
})

# 1. Group by one column and get the average grade
# print(df.groupby(['school', 'sex'])['G3'].mean())

# print(df.groupby('school')['G3'].agg(['count', 'mean', 'max']))



summary = df.groupby(['school', 'sex']).agg(
    avg_grade=('G3', 'mean'),
    total_absences=('absences', 'sum'),
    student_count=('G3', 'count')
).reset_index()

print(summary)