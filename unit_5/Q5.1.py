import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# 1. Create student dataset
np.random.seed(10)

students = [f"Student {i}" for i in range(1, 26)]

data = {
    "Name": students,
    "Python": np.random.randint(40, 100, 25),
    "Java": np.random.randint(40, 100, 25),
    "Maths": np.random.randint(40, 100, 25),
    "AI": np.random.randint(40, 100, 25),
    "DBMS": np.random.randint(40, 100, 25)
}

df = pd.DataFrame(data)

# 2. Calculate total and percentage
subjects = ["Python", "Java", "Maths", "AI", "DBMS"]

df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / 5

# 3. Assign grades
def calculate_grade(percentage):
    if percentage >= 90:
        return "A"
    elif percentage >= 75:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 40:
        return "D"
    else:
        return "F"

df["Grade"] = df["Percentage"].apply(calculate_grade)

print("STUDENT PERFORMANCE DATA")
print(df)

# 4. Subject averages
averages = df[subjects].mean()

print("\nSubject Averages:")
print(averages)

print("\nClass Average Percentage:")
print(df["Percentage"].mean())

# 5. Bar Chart - Average marks per subject
plt.figure(figsize=(9, 5))

bars = plt.bar(
    averages.index,
    averages.values,
    color=["skyblue", "orange", "lightgreen", "violet", "salmon"],
    label="Average Marks"
)

plt.bar_label(bars, fmt="%.2f")
plt.title("Average Marks per Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.ylim(0, 110)
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.legend()

plt.tight_layout()
plt.savefig("subject_average.png", dpi=300)
plt.show()

# 6. Pie Chart - Grade distribution
grade_counts = df["Grade"].value_counts().reindex(
    ["A", "B", "C", "D", "F"], fill_value=0
)

plt.figure(figsize=(7, 7))

plt.pie(
    grade_counts,
    labels=grade_counts.index,
    autopct="%1.1f%%",
    explode=[0.1, 0, 0, 0, 0],
    startangle=90,
    shadow=True
)

plt.title("Student Grade Distribution")
plt.legend(title="Grades")
plt.savefig("grade_distribution.png", dpi=300)
plt.show()

# 7. Histogram - Overall percentage distribution
plt.figure(figsize=(9, 5))

plt.hist(
    df["Percentage"],
    bins=8,
    color="cornflowerblue",
    edgecolor="black",
    label="Students"
)

plt.title("Distribution of Overall Percentages")
plt.xlabel("Percentage")
plt.ylabel("Number of Students")
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.legend()

plt.tight_layout()
plt.savefig("percentage_histogram.png", dpi=300)
plt.show()

print("\nAll three charts saved successfully!")