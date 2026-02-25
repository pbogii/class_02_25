class Student: 
    score = 0

    def learn(self, test):
        self.score += test

    def __str__(self):
        return (f"{self.name}, {self.age}, {self.height}, {self.gender}, {self.score}")

    def __init__(self, name, age, height, gender):
        self.name = name
        self.age = age
        self.height = height
        self.gender = gender




lajos = Student("Lajos", 19, 200, "fiu")
anna = Student("Anna", 18, 165, "lany")


print(lajos.score)
print(lajos.name)
print(lajos.age)
lajos.learn(10)
lajos.learn(200)
print(lajos.gender)
print(lajos.score)

anna.learn(500)
print(anna.score)
print(anna)

print(lajos)