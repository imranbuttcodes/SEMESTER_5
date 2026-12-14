import numpy as np
import pandas as pd


df = pd.read_csv("student-mat.csv", sep=";")

grouped_df = (
    df.groupby(['school', 'sex', 'famsup'])
    .agg({
        'G3': ['count', 'mean', 'std'],
        'absences': 'median',
        'G1': 'max'
    })
)

grouped_df.columns = [f"{col}_{stat}" for col, stat in grouped_df.columns]

grouped_df = grouped_df.reset_index()

grouped_df = grouped_df.sort_values(by='G3_mean', ascending=False)

print(grouped_df.to_string(index=False))