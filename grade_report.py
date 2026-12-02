students = [{'name': 'Alice', 'maths': 85, 'english': 90, 'science': 88}, {'name': 'Bob', 'maths': 78, 'english': 82, 'science': 80}, {'name': 'Luyanda', 'maths': 98, 'english': 52, 'science': 90}, {'name': 'jack', 'maths': 81, 'english': 42, 'science': 70}, {'name': 'Cris', 'maths': 48, 'english': 52, 'science': 30}]

results = []
for student in students:
    total_grade = student['maths'] + student['english'] + student['science']
    average_grade = total_grade / 3

    if average_grade >= 80:
        grade = "A"
        status = "Pass"

    elif average_grade >= 70 and average_grade < 80:
        grade = "B"
        status = "Pass"

    elif average_grade >= 60 and average_grade < 70:
        grade = "C"
        status = "Pass"

    elif average_grade >= 50 and average_grade < 60:
        grade = "D"
        status = "Pass"

    elif average_grade < 50 and average_grade < 40:
        grade = "needs intervention"
        status = "Fail"

    else:
        grade = "F"
        status = "Fail"

    results.append({'name': student['name'], 'average': average_grade, 'grade': grade, 'status': status})


clas = 0
for result in results:
    clas = result['average'] + clas

class_average = clas / len(results)

highest_mark = max(results, key=lambda x: x['average'])
lowest_mark = min(results, key=lambda x: x['average'])

print("Class Report")
print("=" * 50)
for result in results:
    print(f"Name: {result['name']}, Average: {result['average']:.2f}, Grade: {result['grade']}, Status: {result['status']}")

print("=" * 50)
print(f"Class Average: {class_average:.2f}")
print(f"Highest Mark: {highest_mark['name']} ({highest_mark['average']:.2f})")
print(f"Lowest Mark: {lowest_mark['name']} ({lowest_mark['average']:.2f})")

while True:
    search_name = input("Enter a student's name to search (or 'quit' to exit): ")
    if search_name.lower() == 'quit':
        break

    found_student = next((student for student in results if student['name'] == search_name), None)
    if found_student:
        print(f"Name: {found_student['name']}, Average: {found_student['average']:.2f}, Grade: {found_student['grade']}, Status: {found_student['status']}")
    else:
        print("Student not found.")
