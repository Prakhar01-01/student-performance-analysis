import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv("data/RGR.csv")

print(df.head())
print(df.tail())
print(df.shape)
print(df.columns)
print(df.dtypes)
numeric_cols = ["Attendance", "Midterm", "Exam_Marks", "Study_Hours"]
print(df[numeric_cols].mean())
print(df[numeric_cols].median())
print(df[numeric_cols].min())
print(df[numeric_cols].max())
print(df[numeric_cols].var())
print(df[numeric_cols].std())
print(df["Department"].value_counts())
print(df["Department"].value_counts(normalize=True)*100)
print(df.groupby("Department")["Exam_Marks"].mean())
print("Highest exam marks:", df.loc[df["Exam_Marks"].idxmax()]) 
print("Lowest exam marks:", df.loc[df["Exam_Marks"].idxmin()]) 
print("Average attendance:", df["Attendance"].mean()) 
print("Average study hours:", df["Study_Hours"].mean())
df["Department"].value_counts().plot(kind = "bar")
plt.show()
df["Exam_Marks"].plot(kind="box")
plt.show()
df["Exam_Marks"].plot(kind="hist")
plt.show()
df["Department"].value_counts().plot(kind = "pie")
plt.show()
# Department with highest average exam marks
dept_avg = df.groupby("Department")["Exam_Marks"].mean()

print("Department with highest average marks:", dept_avg.idxmax())
print("Highest department average:", dept_avg.max())
