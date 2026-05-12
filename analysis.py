import pandas as pd

mat = pd.read_csv("data/student-mat.csv", sep=",")

print(mat.head())

print(mat.describe())