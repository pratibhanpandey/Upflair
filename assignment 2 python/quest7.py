#student scoring above average marks
students = {
    "Rahul": 80,
    "Priya": 95,
    "Aman": 70,
    "Riya": 90
}

avg = sum(students.values()) / len(students)

print("Average =", avg)

print("Students above average:")
for name, marks in students.items():
    if marks > avg:
        print(name, marks)