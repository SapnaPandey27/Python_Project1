
import pandas as pd
import numpy as np

# Generate sample student marks data
np.random.seed(42) # for reproducibility

students = [f'Student_{i}' for i in range(1, 21)]
subjects = ['Math', 'Science', 'English', 'Hindi', 'Art']

data = {
    'Student Name': np.random.choice(students, size=100),
    'Subject': np.random.choice(subjects, size=100),
    'Marks': np.random.randint(40, 100, size=100)
}

df = pd.DataFrame(data)

print("Sample of the generated student marks data:")
print(df.head())
print("\n")

print("Basic descriptive statistics:")
print(df.describe())
print("\n")

# Analyze performance trends

# 1. Average marks per subject
print("Average marks per subject:")
print(df.groupby('Subject')['Marks'].mean().sort_values(ascending=False))
print("\n")

# 2. Overall average marks per student
print("Overall average marks per student (top 5):")
print(df.groupby('Student Name')['Marks'].mean().sort_values(ascending=False).head(5))
print("\n")

print("Overall average marks per student (bottom 5):")
print(df.groupby('Student Name')['Marks'].mean().sort_values(ascending=True).head(5))
print("\n")

# 3. Number of students per subject
print("Number of records per subject (indicating participation/assessments):")
print(df['Subject'].value_counts())