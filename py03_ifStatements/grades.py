# Name: Russell Hinderman
# Date: November 30, 2026
# Program: grades.py
# Description: Checks a student's score and prints the letter grade and whether they passed.

# Input
name = input("Student name: ")
score = int(input("Score from 0 to 100: "))

# Processing and Output
if score < 0 or score > 100:
    print("Error: score must be 0 to 100")
else:
    # Processing: pick the letter grade, highest first
    if score >= 90:
        letter = "A"
    elif score >= 80:
        letter = "B"
    elif score >= 70:
        letter = "C"
    elif score >= 60:
        letter = "D"
    else:
        letter = "F"

    # Output
    print()
    print(f"{name} grade {letter}")
    if score >= 60:
        print(f"{name} passed")
    else:
        print(f"{name} did not pass")
