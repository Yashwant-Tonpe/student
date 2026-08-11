marks = []

for i in range(5):
    print("Student", i + 1)
    
    subject1 = float(input("Enter marks for Subject 1: "))
    subject2 = float(input("Enter marks for Subject 2: "))
    
    marks.append((subject1, subject2))

print("\nStudent Marks:")
for i in range(5):
    print("Student", i + 1, 
          "- Subject 1:", marks[i][0], 
          "Subject 2:", marks[i][1])

