#QUESTION 4
# Define Object Oriented Programming (OOP) and explain its significance in software development.
# This means organising your code into neat little boxes that have their own propeerties and behaviours.
            # OR
# It is a way of designing programmes around objects.
 
# It significance in software development;
# It helps developers create scalable systems where it is easy to add new features.
#  It helps in easy maintenance like fixing bugs without breaking everything.
#It helps in faster development like you can reuse the code several times.

# What is a class in OOP and how does it differ from an object.
# A class is a blueprint or template used to create objects while an object is an instance
#  of a class. It the real usable entity created from a blue print.
 
# A python function that takes two parameters and returns their sum
def add_numbers(a,b):
 return 5+10
m=add_numbers(5,10)
print(m)  
 
 #def means tpo define we have to first define our work.
 #Then return is what we want to be  the output.

#  Create a class called Car with attributes brand ,name and color. Instantiate an object of the 
# Car class and print its attributes.. (5 marks) 
# Instantiate an object of Car
# Instantiate means to create an object from a class.
class Car:
    def __init__(self, brand, name, color):
        self.brand = brand
        self.name = name
        self.color = color

# Create an object (instance) of Car
my_car = Car("Toyota", "Corolla", "Blue")

# Print attributes
print("Brand:", my_car.brand)
print("Name:", my_car.name)
print("Color:", my_car.color)


# Here we define the start_engine and say its self.
def start_engine(self):
        print(f"The engine of the {self.brand} {self.name} has started.")

# Here i create  an instance of Car
my_car = Car("Toyota", "Corolla", "Blue")

#   Add a method called start_engine to the Car class that prints a message saying the engine 
# of the car has started. Create an instance of Car and call the method. (5 marks)

class Car:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def start_engine(self):
        print(f"The engine of the {self.brand} {self.model} has started.")

# Create an instance of Car
my_car = Car("Toyota", "Corolla")

# Call the method
my_car.start_engine()




