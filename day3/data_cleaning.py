import pandas as pd

# 1. Create a DataFrame
data = {
    "Name": ["Asha", "Rahul", "Priya", "Kiran", None],
    "Age": [21, 22, None, 24, 23],
    "Marks": [85, 78, 92, None, 88]
}
df = pd.DataFrame(data)
print("Original DataFrame:")
print(df)

# 2. View basic information
print("\nFirst 2 rows:")
print(df.head(2))
print("\nDataFrame info:")
print(df.info())

# 3. Find missing values
print("\nMissing values:")
print(df.isnull().sum())

# 4. Fill missing values
df_filled = df.fillna({"Age": df["Age"].mean(), "Marks": df["Marks"].mean()})
df_filled["Name"] = df_filled["Name"].fillna("Unknown")
print("\nDataFrame after filling missing values:")
print(df_filled)

# 5. Drop rows containing missing values
df_dropped = df.dropna()
print("\nDataFrame after dropping missing rows:")
print(df_dropped)

# 6. Select a column
print("\nNames:")
print(df["Name"])

# 7. Filter rows
print("\nStudents with Marks greater than 80:")
print(df[df["Marks"] > 80])

# 8. Sort values
print("\nSorted by Marks:")
print(df.sort_values(by="Marks", ascending=False))

# 9. Group and summarize data
summary = df_filled.groupby("Name")["Marks"].mean()
print("\nAverage marks by name:")
print(summary)

# 10. Add a new column
df_filled["Result"] = df_filled["Marks"].apply(
    lambda marks: "Pass" if marks >= 40 else "Fail"
)
print("\nDataFrame with Result column:")
print(df_filled)

# 11. Check and remove duplicate rows
print("\nDuplicate rows:")
print(df_filled.duplicated().sum())
df_unique = df_filled.drop_duplicates()
print("DataFrame after removing duplicates:")
print(df_unique)

# 12. Rename a column
print("\nDataFrame with renamed column:")
print(df_filled.rename(columns={"Marks": "Score"}))

# 13. Select rows and columns
print("\nSelected rows and columns:")
print(df_filled.loc[0:2, ["Name", "Age"]])

# 14. Filter using multiple conditions
print("\nStudents who are at least 22 with marks above 80:")
print(df_filled[(df_filled["Age"] >= 22) & (df_filled["Marks"] > 80)])

# 15. Describe numerical data
print("\nNumerical summary:")
print(df_filled.describe())

# 16. Check column data types
print("\nColumn data types:")
print(df_filled.dtypes)

# 17. Replace values
print("\nReplaced Result values:")
print(df_filled.replace({"Result": {"Pass": "Passed", "Fail": "Failed"}}))

# 18. Count values in a column
print("\nResult counts:")
print(df_filled["Result"].value_counts())


