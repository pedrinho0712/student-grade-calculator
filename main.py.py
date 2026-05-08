# Student Grade Calculator
# This program demonstrates variables, conditions,
# loops, functions, lists, dictionaries, and error handling.


# Variables of different data types
school_name = "Bethesda University"   # str
passing_grade = 60                    # int
average_grade = 84.5                  # float
class_active = True                   # bool


# Dictionary storing student names and grades
grades = {
    "Pedro": 92,
    "Lucas": 75,
    "Maria": 58,
    "Anna": 88
}


# Function to check if a student passed
def check_pass(grade):
    if grade >= passing_grade:
        return "Pass"
    else:
        return "Fail"


# Display program title
print(f"Welcome to the {school_name} Grade Calculator")
print(f"Class active: {class_active}")
print(f"Current class average: {average_grade}\n")


# Loop through dictionary and display grades
for student, grade in grades.items():

    result = check_pass(grade)

    print(f"{student} scored {grade} - {result}")


print("\nGrade Lookup Tool")


# Try/except block to handle errors
try:

    student_name = input("Enter a student name: ")

    if student_name in grades:

        print(f"{student_name}'s grade is {grades[student_name]}")

    else:

        print("Student not found.")

except Exception as error:

    print("An error occurred:", error)