import pandas as pd

df = pd.read_csv("data.csv")

# Clean column names (mandatory in real-world ML)
df.columns = df.columns.str.strip()

print("missing values:\n", df.isnull().sum())

df['Age'] = df['Age'].fillna(df['Age'].mean()) 
df['Score'] = df['Score'].fillna(0)

print("\nCleaned Data:\n", df)