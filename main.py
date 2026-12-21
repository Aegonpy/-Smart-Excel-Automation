# 0. Import section
import os
import pandas as pd
import numpy as np


# 1. Read CSV file
file_path = "Data/students.csv"

try:
    df = pd.read_csv(file_path)
except FileNotFoundError:
    print("Error: File not found!")
    raise SystemExit


# 2. Check required columns
required_columns = ["Name", "Age", "Score", "City"]

if not set(required_columns).issubset(df.columns):
    print("Error: Some required columns are missing!")
    raise SystemExit

print("All required columns exist.")


# 3. Convert columns to numeric values
df["Age"] = pd.to_numeric(df["Age"], errors="coerce")
df["Score"] = pd.to_numeric(df["Score"], errors="coerce")


# 4. Remove duplicate rows and count records
df = df.drop_duplicates().copy()
total_records = len(df)


# 5. Identify invalid age and score rows
age_invalid = (
    (df["Age"] < 18) |
    (df["Age"] > 30) |
    (df["Age"].isna())
)

score_invalid = (
    (df["Score"] < 0) |
    (df["Score"] > 100) |
    (df["Score"].isna())
)

invalid_age_count = int(age_invalid.sum())
invalid_score_count = int(score_invalid.sum())

# A row is invalid if its age OR score is invalid.
invalid_mask = age_invalid | score_invalid

invalid_data = df.loc[invalid_mask].copy()
clean_data = df.loc[~invalid_mask].copy()


# 6. Add an error reason to invalid rows
invalid_age_rows = (
    (invalid_data["Age"] < 18) |
    (invalid_data["Age"] > 30) |
    (invalid_data["Age"].isna())
)

invalid_score_rows = (
    (invalid_data["Score"] < 0) |
    (invalid_data["Score"] > 100) |
    (invalid_data["Score"].isna())
)

missing_both = (
    invalid_data["Age"].isna() &
    invalid_data["Score"].isna()
)

both_invalid = invalid_age_rows & invalid_score_rows

invalid_data["Error Reason"] = np.select(
    [
        missing_both,
        both_invalid,
        invalid_age_rows,
        invalid_score_rows
    ],
    [
        "Missing Age & Score",
        "Invalid Age & Score",
        "Invalid Age",
        "Invalid Score"
    ],
    default="Unknown"
)

invalid_data_count = len(invalid_data)


# 7. Handle missing values in valid data
# Age and Score are already valid in clean_data.
clean_data["City"] = clean_data["City"].fillna("Unknown")
clean_data["Name"] = clean_data["Name"].fillna("Unknown")


# 8. Filter students with scores of 70 or higher
# Keep clean_data as the full valid dataset.
qualified_data = clean_data.loc[
    (clean_data["Score"] >= 70) &
    (clean_data["Score"] <= 100)
].copy()


# 9. Sort qualified students
qualified_data = qualified_data.sort_values(
    by=["Age", "Score"],
    ascending=[True, False]
)


# 10. Calculate city statistics
city_stats = (
    qualified_data.groupby("City")["Score"]
    .mean()
    .reset_index()
)

city_stats.columns = ["City", "Average Score"]
city_stats["Average Score"] = city_stats["Average Score"].round(2)


# 11. Calculate general statistics
total_students = len(qualified_data)

if total_students > 0:
    average_score = round(qualified_data["Score"].mean(), 2)
    max_score = qualified_data["Score"].max()
    min_score = qualified_data["Score"].min()
else:
    average_score = np.nan
    max_score = np.nan
    min_score = np.nan


stats = pd.DataFrame({
    "Metric": [
        "Total Records",
        "Qualified Students (Score >= 70)",
        "Average Score",
        "Highest Score",
        "Lowest Score",
        "Invalid Age Rows",
        "Invalid Score Rows",
        "Invalid Data Rows"
    ],
    "Value": [
        total_records,
        total_students,
        average_score,
        max_score,
        min_score,
        invalid_age_count,
        invalid_score_count,
        invalid_data_count
    ]
})


# 12. Find top 5 students
top_students = qualified_data.sort_values(
    by=["Score", "Age"],
    ascending=[False, True]
).head(5)


# 13. Calculate data quality percentages
clean_records = len(clean_data)
invalid_records = len(invalid_data)

valid_percentage = (
    (clean_records / total_records) * 100
    if total_records > 0 else 0
)

invalid_percentage = (
    (invalid_records / total_records) * 100
    if total_records > 0 else 0
)


# 14. Create Reports folder if it does not exist
os.makedirs("Reports", exist_ok=True)


# 15. Save cleaned and qualified data
clean_data.to_excel(
    "Reports/cleaned_students.xlsx",
    index=False
)


# 16. Generate Excel report
with pd.ExcelWriter("Reports/student_report.xlsx") as writer:

    stats.to_excel(
        writer,
        sheet_name="Statistics",
        index=False
    )

    city_stats.to_excel(
        writer,
        sheet_name="City Statistics",
        index=False
    )

    top_students.to_excel(
        writer,
        sheet_name="Top Students",
        index=False
    )

    qualified_data.to_excel(
        writer,
        sheet_name="Qualified Data",
        index=False
    )

    invalid_data.to_excel(
        writer,
        sheet_name="Invalid Data",
        index=False
    )


# 17. Display final results
print("\n========== DATA SUMMARY ==========")
print(f"Total Records: {total_records}")
print(f"Clean Records: {clean_records}")
print(f"Invalid Records: {invalid_records}")
print(f"Valid Percentage: {valid_percentage:.2f}%")
print(f"Invalid Percentage: {invalid_percentage:.2f}%")
print(f"Qualified Students: {total_students}")
print("==================================")

print("\nReports generated successfully!")
