class Student: 
    name = ""
    age = 0
    height = 0
    gender = ""
    score = 0

    def learn(self, test):
        self.score += test

    def __str__(self):
        return (f"{self.name}, {self.age}, {self.height}, {self.gender}, {self.score}")

lajos = Student()
lajos.name = "Lajos"
lajos.age = 19
lajos.height = 200
lajos.gender = "layn"

print(lajos.score)
print(lajos.name)
print(lajos.age)
print(lajos.learn(10))
lajos.learn(200)
print(lajos.gender)
print(lajos.score)

anna = Student()

print(anna)
print(lajos)