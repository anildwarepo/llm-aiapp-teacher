students = [
    {"name": "Ana", "grade": 8, "club": "Robotics"},
    {"name": "Ben", "grade": 7, "club": "Art"},
    {"name": "Cy", "grade": 8, "club": "Robotics"},
]

for student in students:
    print(f"{student['name']} is in grade {student['grade']}")

print("Grade 8:", [s["name"] for s in students if s["grade"] == 8])

# Counting: one of the most useful tricks in programming
counts = {}
for student in students:
    club = student["club"]
    counts[club] = counts.get(club, 0) + 1
print("Clubs:", counts)

# TRY IT: add yourself to the list.
