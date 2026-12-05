"""
Practice input, type conversion, and conditions.

Ask the user for their age.
If under 18 → print “You are not an adult”.
Else → print “You are an adult”.
Ask for birth year and calculate age (use 2025).

"""
# Get user input for age
user_age = int(input("Enter your age: "))
# Check if the user is an adult or not
if user_age < 18:
    print("You are not an adult.")
else:
    print("You are an adult.")

# Get user input for birth year
birth_year = int(input("Enter your birth year: "))
# Calculate age
current_age = 2025 - birth_year
# Print the calculated age
print(f"Your age is: {current_age}")