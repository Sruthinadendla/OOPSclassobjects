#1.Write a Python program to create a Student class that stores the student’s name and roll number.
#Display both details using an object of the class.
class Student:
    def __init__(self,name,rollNumber):
        self.name=name
        self.rollNumber=rollNumber
    def display(self):
        print(f'Student Name: {self.name}')
        print(f'Roll Number: {self.rollNumber}')
student1 = Student("Sruthi", 101)
student1.display()

#2.Write a Python program to create a Car class with attributes brand and model. Create an object
#and display the car information using a method.
class Car():
    def __init__(self,brand,model):
        self.brand=brand
        self.model=model
    def display(self):
        print(f'car brand is {self.brand} and model is {self.model}')
car1=Car('Mahindra','XUV')
car1.display()

#3.Write a Python class named Book that stores the title and author of a book. Use a constructor
#(__init__) to initialize these details and a method to display them.
class Book:
    def __init__(self,title,author):
        self.title=title
        self.author=author
    def display(self):
        print(f'The title of book is {self.title} and author of the book is {self.author}')
book=Book('Amma dairy lo konni pageelu','Ravi mantri')
book.display()

#4.Write a Python program that defines an Employee class. Store employee name and salary in the
#class and display them using an object.
class Employee:
    def __init__(self,employeeName,salary):
        self.employeeName=employeeName
        self.salary=salary
    def display(self):
        print(f'My sister name is {self.employeeName} and her salary is {self.salary}')
e1=Employee('Surekha','2lakhs')
e1.display()

#5.Write a Python program to create a Rectangle class with attributes length and breadth. Use the
#class to calculate and display the area of the rectangle.
class Rectangle:
    def __init__(self,length,breadth):
        self.length=length
        self.breadth=breadth
    def display(self):
        print(f'The area of rectangle is {self.length*self.breadth}')
r1=Rectangle(12,8)
r1.display()

#6.Write a Python class Laptop with attributes brand and price. Display the laptop details using an
#instance method.
class Laptop:
    def __init__(self,brand,price):
        self.brand=brand
        self.price=price
    def display(self):
        print(f'My laptop brand is {self.brand} and its cost is {self.price}')
l1=Laptop('Hp','70k')
l1.display()

#7.Create a class BankAccount that stores account holder name and balance. Write a method to
#display these details.
class BankAccount:
    def __init__(self,holdername,balance):
        self.holdername=holdername
        self.balance=balance
    def details(self):
        print(f'Bank account holder name is {self.holdername} and balance is {self.balance}')
b1=BankAccount('sruthi',1000)
b1.details()

#8.Define a class Mobile that has brand, model, and price as attributes. Write a method to display all
#these details neatly.
class Mobile:
    def __init__(self,brand,model,price):
        self.brand=brand
        self.model=model
        self.price=price
    def details(self):
        print(f'Mobile brand is {self.brand} and model is {self.model} and its price is {self.price}')
m1=Mobile('Redmi','Note 10s','17k')
m1.details()

#9.Write a Python program to create a MovieTicket class that stores the movie name and seat
#number. Display ticket details using a method.
class MovieTicket:
    def __init__(self,movieName,seatNumber):
        self.movieName=movieName
        self.seatNumber=seatNumber
    def details(self):
        print(f'Movie Name: {self.movieName}')
        print(f'Seat Number: {self.seatNumber}')
movie= MovieTicket("Kanthara", "A6")
movie.details()

#10.Write a Python class Dog with name and breed as data members. Use a method to print a
#message describing the dog using those attributes.
class Dog:
    def __init__(self,name,breed):
        self.name=name
        self.breed=breed
    def describing(self):
        print(f'My dog name is {self.name} and it is a {self.breed}')
dog1=Dog('Buddy','Golden Retriever')
dog1.describing()