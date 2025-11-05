class Student:
    def __init__(self, name, major, gpa):
        self.name = name
        self.major = major
        self.gpa = gpa

    def on_gpa(self):
        if self.gpa >= 3.8:
            return True
        else:
            return False
    pass

