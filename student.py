students = []

for i in range(5):
    name = input("Enter student name: ")
    rollno = input("Enter roll number: ")
    students.append((name, rollno))

print("\nStudent Details:")
for name, rollno in students:
    print("Name:", name, "Roll No:", rollno)

