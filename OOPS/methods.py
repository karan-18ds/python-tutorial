#instance method
#class method
#static method

class Student:

    school = "MHJ"

    def __init__(self, m1, m2, m3):
        self.m1 = m1
        self.m2 = m2
        self.m3 = m3

    def avg(self):  # Instance Method
        return (self.m1 + self.m2 + self.m3) / 3

    @classmethod
    def getSchool(cls):  # Class Method
        return cls.school

    @staticmethod
    def info():  # Static Method
        print("This is Student class.. in abc module")


s1 = Student(34, 67, 32)
s2 = Student(89, 32, 12)

print(s1.avg())
print(Student.getSchool())
Student.info()

# Accessor Methods - Fetching - get
# Mutator Methods - modify - set
