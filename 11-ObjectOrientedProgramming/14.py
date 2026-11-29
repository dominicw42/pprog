class C:
    def __init__(self, name, surname, age, seniority):
        self.name = name
        self.surname = surname
        self.age = age
        self.seniority = seniority

    def __str__(self):
        code = f"{self.surname}{self.name[0]}{self.seniority}"
        return code.upper() if self.age >= 18 else code.lower()


print(C("Anna", "May", 17, 7))     # maya7
print(C("George", "Brown", 21, 4)) # BROWNG4
