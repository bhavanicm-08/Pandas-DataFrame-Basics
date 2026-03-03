import pandas as pd
data = {
    "Name": ["Akshmith", "Roopesh", "Pranvi", "Karan", "Suraksha"],
    "Machine Learning": [85, 78, 92, 74, 88],
    "Python": [90, 82, 89, 70, 91],
    "Java": [88, 76, 95, 72, 84],
    "DBMS":[65,90,69,70,80]
}

df = pd.DataFrame(data)

print("Student Data:\n")
print(df)

print("\nBasic Statistics:\n")
print(df.describe())
