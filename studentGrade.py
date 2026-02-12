students = []


enter_number = int(input('Enter Number of Student :'));

for i in range(enter_number):
    print(f"student : {i+1}");

    name = input('Enter Name');
    math = int(input("Enter Math marks: "))
    english = int(input("Enter English marks: "))
    science = int(input("Enter Science marks: "))

    student = {
        "name" : name,
        "math" : math,
        "english" : english,
        "science" : science,
    };

    students.append(student);


print(students)
    



top_student = None;
highest_average = 0;

for student in students:

    total = 0;
    subject_count = 0;

    for key , value in student.items():
        if isinstance(value , int):
            total += value
            subject_count += 1
            
    average = total / subject_count
    

    if average > highest_average:
        highest_average = average
        top_student = student["name"]
        
 
    if average >= 90:
        grade = "A"
    elif average >= 75:
        grade = "B"
    elif average >= 60:
        grade = "C"
    elif average >= 50:
        grade = "D"
    else:
        grade = "Fail"


    print("Name:", student["name"])
    print("Total:", total)
    print("Average:", average)
    if grade == 'Fail':
        print(f"Work Harder!")
    elif grade == "A":
        print(f"Outstanding")
    print("--------------")

print("Top Student:", top_student)
print("Highest Average:", highest_average)

