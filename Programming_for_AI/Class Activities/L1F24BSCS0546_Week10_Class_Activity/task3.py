import numpy as np
import pandas as pd


df = pd.read_csv("student-mat.csv", sep=";")


df['grade_delta'] = df['G3'] -  df['G1']


pivot_table = df.pivot_table(values= ['grade_delta', 'G3'],index=['Pstatus', 'internet'], columns='studytime', aggfunc=['mean', 'count'], margins=True)

pivot_table = pivot_table.fillna(0).round(2)

print(pivot_table)


