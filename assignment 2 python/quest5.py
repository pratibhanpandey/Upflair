#to find topper from student name and marks
students = (
    ("Rishi", 85),
    ("Riya", 92),
    ("Naman", 88)
)

topper = max(students, key=lambda x: x[1])

print("Topper:", topper[0])
print("Marks:", topper[1])