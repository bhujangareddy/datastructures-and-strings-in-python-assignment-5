# Create a Dictionary of Student Marks

student = {'Alice': 85}

stud_name = input("Enter the student's name: ")

if stud_name in student:
    print(f"{stud_name}'s marks: {student[stud_name]}")
else:
    print("Student not found.")