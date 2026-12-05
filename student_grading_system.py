"""
Practice dictionaries, lists, loops, and averages.

Ask the user for at least 3 students.

Each student gets 3 grades.

Store in a dictionary:

Print each student’s average.

Extra: Show the student with the highest average.

"""
# Define a dictionary to store students and their grades
students = {
    "Ali": [80, 90, 70],
    "Ayşe": [85, 75, 95],
    "Mehmet": [60, 70, 65]
}

# Calculate and print each student's average
student_averages = {}

# Calculate averages for each student
for student, grades in students.items():
    # Calculate the average of the grades
    average = sum(grades) / len(grades)
    # Store the average in the student_averages dictionary
    student_averages[student] = average

# Print each student's average
for student, average in student_averages.items():
    print(f"{student}'s average: {average}")

# Extra: Show the student with the highest average
highest_student = max(student_averages, key=student_averages.get)
print(f"Student with the highest average: {highest_student} ({student_averages[highest_student]})")

# Wait for user input before exiting the program.
print("Please press a button for exit...")
