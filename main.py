
import pandas as pd

# Step 1: Load the student dataset
df = pd.read_csv("data/student_performance.csv")

# Step 2: Display the complete dataset
print("\n===== STUDENT PERFORMANCE DATA =====")
print(df)

# Step 3: Display basic information
print("\n===== DATASET INFORMATION =====")
print(df.info())

# Step 4: Calculate average marks for each student
df["Average"] = df[["Math", "Science", "English"]].mean(axis=1)

print("\n===== STUDENT AVERAGE MARKS =====")
print(df[["Name", "Average"]])

# Step 5: Calculate overall subject averages
print("\n===== SUBJECT AVERAGES =====")
print(df[["Math", "Science", "English"]].mean())

# Step 6: Find the top-performing student
top_student = df.loc[df["Average"].idxmax()]

print("\n===== TOP PERFORMING STUDENT =====")
print("Name:", top_student["Name"])
print("Average:", round(top_student["Average"], 2))




# ==================================
# STEP 7: DATA VISUALIZATION
# ==================================

import matplotlib.pyplot as plt
import seaborn as sns

# Set graph style
sns.set_style("whitegrid")

# Graph 1: Student Average Marks

plt.figure(figsize=(10, 5))

sns.barplot(
    x="Name",
    y="Average",
    data=df,
    hue="Name",
    palette="viridis",
    legend=False
)

plt.title("Student Average Performance")
plt.xlabel("Student Name")
plt.ylabel("Average Marks")
plt.ylim(0, 100)

plt.tight_layout()
plt.savefig("graphs/student_average.png")
plt.show()


# Graph 2: Subject Average Marks

subject_avg = df[["Math", "Science", "English"]].mean()

plt.figure(figsize=(8, 5))

sns.barplot(
    x=subject_avg.index,
    y=subject_avg.values,
    hue=subject_avg.index,
    palette="magma",
    legend=False
)

plt.title("Average Marks by Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.ylim(0, 100)

plt.tight_layout()
plt.savefig("graphs/subject_average.png")
plt.show()


# Graph 3: Student Attendance

plt.figure(figsize=(10, 5))

sns.barplot(
    x="Name",
    y="Attendance",
    data=df,
    hue="Name",
    palette="coolwarm",
    legend=False
)

plt.title("Student Attendance Comparison")
plt.xlabel("Student Name")
plt.ylabel("Attendance (%)")
plt.ylim(0, 100)

plt.tight_layout()
plt.savefig("graphs/attendance.png")
plt.show()

print("\nAll graphs created successfully!")



# ==================================
# STEP 8: PERFORMANCE CLASSIFICATION
# ==================================

def classify_performance(average):

    if average >= 90:
        return "Excellent"

    elif average >= 75:
        return "Good"

    elif average >= 60:
        return "Average"

    else:
        return "Needs Improvement"


# Apply classification to students

df["Performance"] = df["Average"].apply(
    classify_performance
)

print("\n===== STUDENT PERFORMANCE STATUS =====")

print(df[["Name", "Average", "Performance"]])

# Save results

df.to_csv(
    "reports/student_analysis_report.csv",
    index=False
)

print("\nAnalysis report saved successfully!")


# ==================================
# STEP 9: CLASS PERFORMANCE SUMMARY
# ==================================

print("\n===== CLASS PERFORMANCE SUMMARY =====")

print("Total Students:", len(df))

print("Overall Class Average:",
      round(df["Average"].mean(), 2))

print("Highest Student Average:",
      round(df["Average"].max(), 2))

print("Lowest Student Average:",
      round(df["Average"].min(), 2))

print("Average Attendance:",
      round(df["Attendance"].mean(), 2), "%")