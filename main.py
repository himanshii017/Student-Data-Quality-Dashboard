import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/students.csv")
df.columns = df.columns.str.strip()

print("===== DATA QUALITY REPORT =====")

total_records = len(df)
missing_values = df.isnull().sum().sum()
duplicates = df.duplicated().sum()

invalid_emails = 0
for email in df["Email"]:
    if "@" not in str(email):
        invalid_emails += 1

print(f"Total Records: {total_records}")
print(f"Missing Values: {missing_values}")
print(f"Duplicate Records: {duplicates}")
print(f"Invalid Emails: {invalid_emails}")

issues = missing_values + duplicates + invalid_emails
quality_score = ((total_records - issues) / total_records) * 100

print(f"Quality Score: {quality_score:.2f}%")

df_clean = df.drop_duplicates().copy()
df_clean["Name"] = df_clean["Name"].fillna("Unknown")

df_clean.to_csv("reports/cleaned_students.csv", index=False)

report = pd.DataFrame({
    "Metric": ["Total Records", "Missing Values", "Duplicate Records", "Invalid Emails", "Quality Score"],
    "Value": [total_records, missing_values, duplicates, invalid_emails, f"{quality_score:.2f}%"]
})

report.to_csv("reports/quality_report.csv", index=False)

labels = ["Missing", "Duplicates", "Invalid Emails"]
values = [missing_values, duplicates, invalid_emails]

plt.bar(labels, values)
plt.title("Data Quality Issues")
plt.ylabel("Count")
plt.savefig("reports/data_quality_chart.png")
plt.show()

print("\nFiles generated successfully in reports folder!")