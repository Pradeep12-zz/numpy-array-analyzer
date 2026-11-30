import pandas as pd

# Read number of students
n = int(input().strip())

records = []
for _ in range(n):
    data = input().split()
    name = data[0]
    marks = float(data[1])
    attendance = float(data[2])
    records.append({"name": name, "marks": marks, "attendance": attendance})

# Create Pandas DataFrame
df = pd.DataFrame(records)

# Filter eligible students (marks >= 60 and attendance >= 75)
eligible = df[(df["marks"] >= 60) & (df["attendance"] >= 75)]

if eligible.empty:
    print("No Eligible students")
else:
    # Sort by marks descending, then name alphabetically ascending
    eligible_sorted = eligible.sort_values(
        by=["marks", "name"], ascending=[False, True]
    )
    print(eligible_sorted.to_string(index=False))
    print(f"Total eligible count: {len(eligible_sorted)}")
