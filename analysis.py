import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("students.csv")
print(df)

# Average Column
df["Average"] = df[["Math","English","Science"]].mean(axis=1)
print(df)

top_student = df.sort_values(by="Average", ascending= False)
print(top_student.head(1))

lowest_student = df.sort_values(by="Average", ascending= True)
print(lowest_student.head(1))

print("Average")
high_students = df[df["Average"] > 80]
print(high_students)

df.plot( x = "Name", y="Average", kind="bar")
plt.show()

df.to_csv("result_analysis.csv",index= False)