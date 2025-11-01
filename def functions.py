import csv
import statistics

# menu page 
print("===================================")
print("      Welcome to GradeBook Analyzer")
print("===================================")

while True:
    print("\n1. Enter data manually")
    print("2. Exit")
    print('===================================')

    choice = input("Enter your choice (1/2): ")

# task 2 what will menu choices do 
    marks = {}

    if choice == '1':
        n = int(input("How many students? "))
        for i in range(n):
            name = input(f"Enter name of student {i+1}: ")
            score = float(input(f"Enter marks of {name}: "))
            marks[name] = score

    
    elif choice == '2':
        print("Goodbye!")
        break

    else:
        print("Invalid choice! Try again.")
        continue

    if not marks:
        print("No data found. Try again.")
        continue

# all the formula avg, median, high, low
    avg = sum(marks.values()) / len(marks)
    med = statistics.median(marks.values())
    print(f"\nAverage Marks: {avg:.2f}")
    print(f"Median Marks: {med}")
    
def max_marks(marks):
    name=max(marks, key=marks.get)
    print('Highest marks:',marks[name])
    print('topper name is:',name)
max_marks(marks)
def low_marks(marks):
    name=min(marks, key=marks.get)
    print('Lowest marks:',marks[name])
    print('lowest scorer name is:',name)
low_marks(marks)

# task 4 assigning grades according to the marks 
grades = {}
for name, score in marks.items():
    if score >= 90:
        grades[name] = 'A'
    elif score >= 80:
        grades[name] = 'B'
    elif score >= 70:
        grades[name] = 'C'
    elif score >= 60:
        grades[name] = 'D'
    else:
        grades[name] = 'F'

# grade distribution count
    grade_count = {"A":0, "B":0, "C":0, "D":0, "F":0}
    for g in grades.values():
        grade_count[g] += 1

# decorative table having name marks and grades of the students 
    print("\n----------------------------")
    print(f"{'Name'}\t\t{'Marks'}\t\t{'Grade'}")
    print("----------------------------")
    for name in marks:
        print(f"{name:}\t\t{marks[name]}\t\t{grades[name]}")
    print("----------------------------")

    

    print("\nGrade Distribution:")
    for key, value in grade_count.items():
        print(f"{g}: {c}")

    

