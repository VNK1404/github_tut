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

# Usage
if __name__ == "__main__":
    dog = Dog()
    bird = Bird()
    
    print(dog.speak())  # Output: Woof!
    print(dog.move())   # Output: Running on four legs
    
    print(bird.speak()) # Output: Chirp!
    print(bird.move())  # Output: Flying in the sky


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

# Usage
if __name__ == "__main__":
    rect = Rectangle(5, 3)
    print(f"Area: {rect.area()}")        # Output: Area: 15
    print(f"Perimeter: {rect.perimeter()}")  # Output: Perimeter: 16