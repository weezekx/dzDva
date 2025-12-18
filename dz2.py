import random

class Dog:
    def __init__(self, name):
        self.name = name
        self.happiness = 50
        self.energy = 50
        self.alive = True

    def to_eat(self):
        print("Собака їсть")
        self.energy += 10
        self.happiness += 5

    def to_sleep(self):
        print("Собака спить")
        self.energy += 15
        self.happiness += 2

    def to_play(self):
        print("Собака грається")
        self.energy -= 10
        self.happiness += 10

    def to_walk(self):
        print("Собака гуляє")
        self.energy -= 5
        self.happiness += 7

    def is_alive(self):
        if self.energy <= 0:
            print("Собака дуже втомилась")
            self.alive = False
        elif self.happiness <= 0:
            print("Собака сумує і хворіє")
            self.alive = False
        elif self.happiness >= 100:
            print("Собака дуже щаслива")
            self.alive = False

    def end_of_day(self):
        print("Рівень щастя:", self.happiness)
        print("Рівень енергії:", self.energy)

    def live(self, day):
        day = "День " + str(day) + " життя " + self.name
        print(f"{day:=^50}")

        action = random.randint(1, 4)

        if action == 1:
            self.to_eat()
        elif action == 2:
            self.to_sleep()
        elif action == 3:
            self.to_play()
        elif action == 4:
            self.to_walk()

        self.end_of_day()
        self.is_alive()


dog = Dog(name="pipa")

for day in range(365):
    if not dog.alive:
        break
    dog.live(day)










"""
class Student:
    height = 160
    def __init__(self):
        print(self.height)
        self.height +=10
dima = Student()
arina = Student()
"""



"""
class Student:
    print("Привіт група 1212")
    def __init__(self,height,weight, age):
        self.height = height
        self.weight = weight
        self.age = age
        print("Я навчаюсь в академії IT_Step")

oleksandr = Student(height=170,weight=60,age=12)
vlad = Student(height=180,weight=65,age = 14)
print(oleksandr.height)
print(oleksandr.weight)
print(oleksandr.age)
print(vlad.height)
print(vlad.weight)
print(vlad.age)
"""
