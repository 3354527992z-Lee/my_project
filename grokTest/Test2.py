def calculate_average(intList):
    count = 0
    for i in intList:
        count += i
    average = count / len(intList)
    print(len(intList))
    return average
print(calculate_average([2, 4, 8, 14]))

def maxScore(studentDict):
    for key, value in studentDict.item():

        max(studentDict.value)

numbers = [1, 2, 3, 4, 5, 6]
numbers1 = [x**2 for x in numbers if x % 2 == 0]
print(numbers1)

class Student():
    def __init__(self, name, score):
        self.name = name
        self.score = score
    
    def get_grade(self):
        if self.score >= 90:
            return 'A'
        elif 80 <= self.score <=89:
            return 'B'
        else:
            return 'C'

student = Student('Alice', 85)
out = student.get_grade()
print(out)

def add(a, b):
    b = int(b)
    return a + b
result = add(5, '10')
print(result)





