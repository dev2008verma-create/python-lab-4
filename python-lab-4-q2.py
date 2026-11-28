
import pandas as pd

# Read number of students
n = int(input())

# Store student records
records = []

for i in range(n):
    name, marks, attendance = input().split()

    records.append({
        "Name": name,
        "Marks": int(marks),
        "Attendance": int(attendance)
    })

# Create DataFrame
df = pd.DataFrame(records)

# Filter eligible students
eligible = df[
    (df["Marks"] >= 60) &
    (df["Attendance"] >= 75)
]

# Sort by marks descending and name alphabetically
eligible = eligible.sort_values(
    by=["Marks", "Name"],
    ascending=[False, True]
)

# Display results
if eligible.empty:
    print("No Eligible Students")
else:
    print(eligible.to_string(index=False))

print("Total Eligible:", len(eligible))
