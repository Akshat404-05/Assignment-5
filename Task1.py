students = {
    "Akshat": 92,
    "Rahul": 85,
    "Priya": 90,
    "Anjali": 88,
    "Rohan": 76
}

name = input("Enter the student's name: ")

if name in students:
    print(f"{name}'s marks:, {students[name]}")
else:
    print("Student not found.")