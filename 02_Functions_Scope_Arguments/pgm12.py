college = "DYP College"   # Global variable
 
def show_student(name, marks):
    result = "Pass"        # Local variable
    print("College:", college)
    print("Student:", name)
    print("Marks:", marks)
    print("Result:", result)
 
students = [
    ["Amit", [75, 80, 70]],
    ["Neha", [85, 90, 88]]
]
 
for student in students:
    show_student(student[0], student[1])
    print()
