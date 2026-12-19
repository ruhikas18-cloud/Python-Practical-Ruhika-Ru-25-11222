import csv
import json
import xml.etree.ElementTree as ET
from statistics import mean
from html import escape

# Sample student records
records = [
    ["ID", "Name", "Category", "Score", "Status"],
    ["S101", "Riya", "CSE", "85", "Pass"],
    ["S102", "Aman", "AIML", "92", "Pass"],
    ["S103", "Priya", "CSE", "65", "Pass"],
    ["S104", "Rahul", "AIML", "45", "Fail"],
    ["S105", "Neha", "IT", "88", "Pass"],
    ["S106", "Arjun", "CSE", "76", "Pass"],
    ["S107", "Meera", "IT", "55", "Pass"],
    ["S108", "Karan", "AIML", "95", "Pass"],
    ["S109", "Anjali", "CSE", "72", "Pass"],
    ["S110", "Vikram", "IT", "40", "Fail"]
]

# Create CSV file
with open("students.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerows(records)

print("CSV file created successfully!")

# Read CSV file
with open("students.csv", "r") as file:
    reader = csv.DictReader(file)
    data = list(reader)

# Convert data types
for record in data:
    record["Score"] = int(record["Score"])

# Set threshold
threshold = 70

# Filter records
filtered_data = [
    record for record in data
    if record["Score"] >= threshold
]

# Calculate summary statistics
scores = [record["Score"] for record in data]

print("\n===== SUMMARY STATISTICS =====")
print("Total Records:", len(data))
print("Mean Score:", mean(scores))
print("Minimum Score:", min(scores))
print("Maximum Score:", max(scores))

# Group-wise statistics
groups = {}

for record in data:
    category = record["Category"]

    if category not in groups:
        groups[category] = []

    groups[category].append(record["Score"])

print("\n===== GROUP STATISTICS =====")

for category, values in groups.items():
    print("\nCategory:", category)
    print("Count:", len(values))
    print("Mean:", mean(values))
    print("Minimum:", min(values))
    print("Maximum:", max(values))

# Export JSON
with open("students.json", "w") as file:
    json.dump(filtered_data, file, indent=4)

print("\nJSON file created!")

# Create XML
root = ET.Element("Students")

for record in filtered_data:
    student = ET.SubElement(root, "Student")

    for key, value in record.items():
        element = ET.SubElement(student, key)
        element.text = str(value)

tree = ET.ElementTree(root)
ET.indent(tree, space="    ")

tree.write(
    "students.xml",
    encoding="utf-8",
    xml_declaration=True
)

print("XML file created!")

# Create HTML report
with open("report.html", "w") as file:

    file.write("""
    <!DOCTYPE html>
    <html>
    <head>
    <title>Student Report</title>
    <style>
        body {
            font-family: Arial;
            background-color: #f4f4f4;
            padding: 20px;
        }

        h1 {
            text-align: center;
            color: #333;
        }

        table {
            width: 100%;
            border-collapse: collapse;
            background: white;
        }

        th {
            background-color: #3949ab;
            color: white;
        }

        th, td {
            border: 1px solid #ddd;
            padding: 12px;
            text-align: center;
        }

        tr:nth-child(even) {
            background-color: #eeeeee;
        }
    </style>
    </head>
    <body>
    <h1>Student Performance Report</h1>
    <h3>Students scoring 70 or above</h3>
    <table>
    <tr>
        <th>ID</th>
        <th>Name</th>
        <th>Category</th>
        <th>Score</th>
        <th>Status</th>
    </tr>
    """)

    for record in filtered_data:
        file.write("<tr>")

        for value in record.values():
            file.write(
                f"<td>{escape(str(value))}</td>"
            )

        file.write("</tr>")

    file.write("""
    </table>
    </body>
    </html>
    """)

print("HTML report created!")

print("\n===== EXPORT COMPLETED =====")
print("Filtered Records:", len(filtered_data))
print("Threshold:", threshold)
print("Files generated:")
print("1. students.csv")
print("2. students.json")
print("3. students.xml")
print("4. report.html")