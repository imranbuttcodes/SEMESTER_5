import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('student-mat.csv', sep=';')



num_df = df.select_dtypes(include=['int64', 'float64'])
corr_matrix = num_df.corr()
print(corr_matrix)

medu_g3_corr = corr_matrix.loc['Medu', 'G3']
freetime_g3_corr = corr_matrix.loc['freetime', 'G3']

print(f"\nCorrelation between Medu and G3: {medu_g3_corr:.4f}")
print(f"Correlation between freetime and G3: {freetime_g3_corr:.4f}")

g3_corrs = corr_matrix['G3'].drop('G3')
highest_corr_var = g3_corrs.abs().idxmax()
print(f"Variable with highest correlation to G3: {highest_corr_var} ({g3_corrs[highest_corr_var]:.4f})")

plt.figure(figsize=(8, 5))
plt.scatter(df[highest_corr_var], df['G3'], alpha=0.6, color='green')
plt.title(f'{highest_corr_var} vs Final Grade (G3)')
plt.xlabel(highest_corr_var)
plt.ylabel('Final Grade (G3)')
plt.grid(True, linestyle='--', alpha=0.5)
plt.show()
