import numpy as np
import pandas as pd

df_mat = pd.read_csv("student-mat.csv", sep=";")
df_por = pd.read_csv("student-por.csv", sep=";")

common_cols = [
    'school', 'sex', 'age', 'address', 'famsize', 'Pstatus',
    'Medu', 'Fedu', 'Mjob', 'Fjob', 'reason', 'nursery', 'internet'
]

merged_df = pd.merge(
    df_mat, df_por, on=common_cols, how='inner', suffixes=('_mat', '_por')
)

student_count = len(merged_df)
print('student_count:', student_count)

numeric_cols = [
    'G3_mat', 'G3_por', 'studytime_mat', 'failures_mat',
    'Dalc_mat', 'Walc_mat', 'absences_mat', 'goout_mat'
]

selected_subset = merged_df[numeric_cols]
correlation_matrix = selected_subset.corr(method='pearson')

g3_corr = correlation_matrix['G3_mat'].drop('G3_mat')

top_3_pos = g3_corr[g3_corr > 0].sort_values(ascending=False).head(3)
top_3_neg = g3_corr[g3_corr < 0].sort_values(ascending=True).head(3)

print("Full Correlation Matrix:\n", correlation_matrix.round(3))
print("\nTop 3 Strongest Positive Correlations with G3_mat:\n", top_3_pos.round(3))
print("\nTop 3 Strongest Negative Correlations with G3_mat:\n", top_3_neg.round(3))
