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
