
# STEP 1: Import Libraries

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

np.random.seed(42)


# STEP 2: Create 500 Patient Records

df = pd.DataFrame({
    'Patient_ID': range(1, 501),
    'Age': np.random.randint(18, 80, 500),
    'Gender': np.random.choice(['Male', 'Female'], 500),
    'Blood_Pressure': np.random.randint(90, 180, 500),
    'Glucose': np.random.randint(70, 200, 500),
    'BMI': np.round(np.random.uniform(18, 40, 500), 2),
    'Cholesterol': np.random.randint(120, 280, 500)
})

print("\n==============================")
print(" Patient Data Cleaning System")
print("==============================")

print("\nOriginal Patient Dataset:\n")
print(df.head())

print("\nTotal Records:", len(df))


# STEP 3: Intentionally introduce Missing Values

columns = [
    'Age',
    'Gender',
    'Blood_Pressure',
    'Glucose',
    'BMI',
    'Cholesterol'
]

for col in columns:
    missing_indices = np.random.choice(
        df.index,
        size=50,
        replace=False
    )
    df.loc[missing_indices, col] = np.nan

print("\nDataset With Missing Values:\n")
print(df.head(10))


# STEP 4: Detect Missing Values

print("\nMissing Values Detection:\n")
print(df.isnull())


# STEP 5: Display Count Missing Values Per Column

missing_count = df.isnull().sum()

print("\nMissing Values Per Column:\n")
print(missing_count)


# STEP 6: Calculate Missing Percentage

missing_percentage = (df.isnull().sum() / len(df)) * 100

missing_report = pd.DataFrame({
    'Missing_Count': missing_count,
    'Missing_Percentage': missing_percentage
})

print("\nMissing Values Report:\n")
print(missing_report)


# STEP 7: Visualize Missing Values BEFORE Cleaning

plt.figure(figsize=(10, 5))

sns.heatmap(
    df.isnull(),
    cbar=False,
    yticklabels=False,
    cmap='viridis'
)

plt.title('Missing Values Before Cleaning')
plt.xlabel('Columns')
plt.ylabel('Patient Records')
plt.show()


# STEP 8: Store Original Dataset

df_before = df.copy()

missing_before = df.isnull().sum().sum()

print("\nMissing Values Before Cleaning:\n", missing_before)


# STEP 9: Fill Numerical Missing Values Using Median

numerical_columns = [
    'Age',
    'Blood_Pressure',
    'Glucose',
    'BMI',
    'Cholesterol'
]

for col in numerical_columns:
    df[col] = df[col].fillna(df[col].median())

print("\nNumerical Missing Values Filled Using Median")


# STEP 10: Fill Categorical Missing Values Using Mode

df['Gender'] = df['Gender'].fillna(
    df['Gender'].mode()[0]
)

print("Categorical Missing Values Filled Using Mode")


# STEP 11: Verify Missing Values After Cleaning

print("\nMissing Values After Cleaning:\n")
print(df.isnull().sum())

missing_after = df.isnull().sum().sum()

print("\nTotal Missing Values After Cleaning:\n", missing_after)


# STEP 12: Compare dataset Before and After Cleaning

comparison = pd.DataFrame({
    'Before Cleaning': df_before.isnull().sum(),
    'After Cleaning': df.isnull().sum()
})

print("\nBefore and After Cleaning Comparison:\n")
print(comparison)


# STEP 13: Generate Final Cleaning Report

total_records = len(df_before)

rows_removed = len(df_before) - len(df)

if missing_after == 0:
    status = "Successfully Cleaned"
else:
    status = "Cleaning Incomplete"

print("\n========== DATA CLEANING REPORT ==========")

print("Total Records:", total_records)
print("Missing Values Before:", missing_before)
print("Missing Values After:", missing_after)
print("Rows Removed:", rows_removed)
print("Cleaning Status:", status)

print("==========================================")


# STEP 14: Display and Save Cleaned Dataset

print("\nFinal Cleaned Patient Dataset:\n")
print(df.head(20))

df.to_csv(
    'Cleaned_Patient_Data.csv',
    index=False
)

print("\nCleaned Dataset Saved Successfully!\n")


# STEP 15: Visualize Missing Values AFTER Cleaning

plt.figure(figsize=(10, 5))

sns.heatmap(
    df.isnull(),
    cbar=False,
    yticklabels=False,
    cmap='viridis'
)

plt.title('Missing Values After Cleaning')
plt.xlabel('Columns')
plt.ylabel('Patient Records')
plt.show()

# ==================================================
# END OF PATIENT DATA CLEANING SYSTEM
# ==================================================
