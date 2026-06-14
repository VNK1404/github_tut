from abc import ABC, abstractmethod

# Interface (Abstract Base Class)
class Animal(ABC):
    @abstractmethod
    def speak(self):
        pass
    
    @abstractmethod
    def move(self):
        pass

# Implementation classes
class Dog(Animal):
    def speak(self):
        return "Woof!"
    
    def move(self):
        return "Running on four legs"

class Bird(Animal):
    def speak(self):
        return "Chirp!"
    
    def move(self):
        return "Flying in the sky"

class Cat(Animal):
    def speak(self):
        return "Meow!"

    def move(self):
        return "Sneaking quietly"


def demo_animals():
    animals = [Dog(), Bird(), Cat()]
    for animal in animals:
        print(animal.speak())
        print(animal.move())

# add 1 more example of interface and implementation    
class Shape(ABC):
    @abstractmethod
    def area(self):
        pass
    
    @abstractmethod
    def perimeter(self):
        pass

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)


def demo_shapes():
    rect = Rectangle(5, 3)
    print(f"Area: {rect.area()}")
    print(f"Perimeter: {rect.perimeter()}")


if __name__ == "__main__":
    demo_animals()
    demo_shapes()