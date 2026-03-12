import pandas as pd

student_text = """StudentID,Name,Age,Marks,Grade
101,Alice,20,88,A
102,Bob,21,75,B
103,Charlie,19,92,A
104,Diana,22,65,C
105,Ethan,20,78,B
106,Fiona,21,85,A
107,George,23,70,B
108,Hannah,19,95,A
109,Ivan,22,60,C
110,Julia,20,80,B"""

with open("students.csv", "w") as f:
   f.write(student_text)

df = pd.read_csv("students.csv")
print("\n=====================Data read from CSV=====================")
print(df)

print("\n=====================df.head(3)=====================")
print(df.head(3))
print("\n=====================df.describe()=====================")
print(df.describe())
print("\n=====================df.shape=====================")
print(df.shape)
print("\n=====================df.dtypes=====================")
print(df.dtypes)
print("\n=====================df.info()=====================")
print(df.info())
