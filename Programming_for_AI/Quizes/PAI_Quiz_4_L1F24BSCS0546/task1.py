import pandas as pd
import numpy as np

df = pd.read_csv('student-mat.csv', sep=';')

print("Dataset Shape:", df.shape)

cat_cols = df.select_dtypes(include=['object']).columns.tolist()
num_cols = df.select_dtypes(include=['int64', 'float64']).columns.tolist()

print("Categorical Columns:", cat_cols)
print("Numerical Columns:", num_cols)

print("Total Missing Values:", df.isnull().sum().sum())

if df.isnull().sum().sum() == 0:
    np.random.seed(42)
    random_indices = np.random.choice(df.index, size=5, replace=False)
    df.loc[random_indices, 'absences'] = np.nan
    print(f"Injected 5 NaNs into 'absences' at indices: {random_indices}")
