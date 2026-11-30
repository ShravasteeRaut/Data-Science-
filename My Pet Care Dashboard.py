class Pet:
    def __init__(self, name, health):
        self.name = name

        self.__health = 0

        self.set_health(health)

    def get_health(self):
        return self.__health

    def set_health(self, new_health):
        valid = type(new_health) is int and 0 <= new_health <= 100
        if valid:
            self.__health = new_health
        else:
            print(f"Rejected {new_health!r}: health must be between 0 and 100.")
        return valid

    def info(self):
        print(f"{self.name}: Health {self.get_health()}%")

    def care_action(self):
        print(f"{self.name} needs care.")


class Dog(Pet):

    def care_action(self):
        print(f"{self.name} goes for a walk!")


class Cat(Pet):

    def care_action(self):
        print(f"{self.name} plays with a toy!")


class Rabbit(Pet):

    def care_action(self):
        print(f"{self.name} eats fresh vegetables!")


name = input("Dog name? ")
health = int(input("Dog health? "))

pets = [Dog(name, health), Cat("Whiskers", 85), Rabbit("Bunny", 90)]

for pet in pets:
    pet.info()
    pet.care_action()

dog = pets[0]

dog.__health = 999
print("After dog.__health = 999, get health() gives", dog.get_health())
print("Attributes really stored:", sorted(vars(dog)))

for value in [100, -5, "abc"]:
    dog.set_health(value)

print("Final:", dog.get_health(), "health for", dog.name)

Pet("Nobody", -3).info()