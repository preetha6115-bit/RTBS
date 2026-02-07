students = [
    {"name": "Asha", "marks": [78, 85, 90]},
    {"name": "Ravi", "marks": [60, 72, 68]},
    {"name": "Meena", "marks": [92, 88, 95]},
    {"name": "Kiran", "marks": [45, 55, 50]}
]

def calculate_grade(avg):
    if avg >= 90:
        return "A"
    elif avg >= 75:
        return "B"
    elif avg >= 60:
        return "C"
    else:
        return "D"

print("Student Report\n")

for student in students:
    total = sum(student["marks"])
    average = total / len(student["marks"])
    grade = calculate_grade(average)

    print("Name:", student["name"])
    print("Total:", total)
    print("Average:", round(average, 2))
    print("Grade:", grade)
    print("-" * 20)

print("Report generation completed successfully")