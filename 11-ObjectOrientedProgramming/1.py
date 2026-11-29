# class definition
class Student():
    def __init__(self):
        self.name = ""
        self.age = 0
        self.major = ""

def main():
    # object creation based on the class
    student1 = Student()
    student2 = Student()
    student3 = Student()

    student1.name = "Dominic"
    student1.age = 19
    student1.major = "Computer Science"

    student2.name = "Olivia"
    student2.age = 21
    student2.major = "Mathematics"

    student3.name = "Lucas"
    student3.age = 20
    student3.major = "Physics"

    print('LIST OF STUDENTS')
    print('================')
    for s in (student1, student2, student3):
        print(f'{s.name}, {s.age} years old, major: {s.major}')

if __name__ == "__main__":
    main()
