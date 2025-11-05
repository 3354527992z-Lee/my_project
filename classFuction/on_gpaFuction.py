from student import Student

student1 = Student("Jim", "engineer", 3.0)
student2 = Student("denial", "computerScience", 3.9)

studentList = [
    student1,
    student2
]


def name_confirm():
    name = input("Enter a student's name: ")
    i = len(studentList)
    for student in studentList:
        if name == student.name:
            print("find it")
            print(student.on_gpa())
            break
        else:
            i -= 1
    if i == 0:
        print("Error, cannot find this student")

name_confirm()

