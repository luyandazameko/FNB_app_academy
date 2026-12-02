name = input("Please enter your name: ")
grade1 = float(input("Please enter your grade for subject 1 (0-100): "))
grade2 = float(input("Please enter your grade for subject 2 (0-100): "))
grade3 = float(input("Please enter your grade for subject 3 (0-100): "))

average_grade = (grade1 + grade2 + grade3) / 3
if average_grade >= 80:
    grade = "A"

elif average_grade >= 70 and average_grade < 80:
    grade = "B"

elif average_grade >= 60 and average_grade < 70:
    grade = "C"

elif average_grade >= 50 and average_grade < 60:
    grade = "D"  

elif average_grade < 50 and average_grade < 40:
    grade = "needs intervention"

else:
    grade = "F"


print("\n--- Report Card ---")
print(f"Name: {name}")
print(f"Grade 1: {grade1}")
print(f"Grade 2: {grade2}")
print(f"Grade 3: {grade3}")
print(f"Average Grade: {average_grade:.2f}")
print(f"Final Grade: {grade}")